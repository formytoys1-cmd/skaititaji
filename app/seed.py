"""Каталог типов счётчиков по умолчанию и генерация демо-данных."""
from __future__ import annotations

from datetime import date, timedelta

from sqlmodel import Session, select

from app.auth import hash_password
from app.database import engine, init_db
from app.models import (
    Building,
    IntegrationLog,  # noqa: F401  (регистрация модели)
    Meter,
    MeterCategory,
    MeterType,
    Organization,
    Reading,
    ReadingSource,
    ReadingStatus,
    Unit,
    UnitResident,
    User,
    UserRole,
)

# --------------------------------------------------------------------------- #
# Каталог типов счётчиков (config-driven). Добавить тип = добавить запись.
# --------------------------------------------------------------------------- #
DEFAULT_METER_TYPES = [
    dict(code="cold_water", category=MeterCategory.WATER,
         name_lv="Aukstais ūdens", name_ru="Холодная вода", name_en="Cold water",
         unit="m³", decimals=3, icon="💧", color="#0ea5e9", sort_order=10,
         max_plausible_consumption=60.0),
    dict(code="hot_water", category=MeterCategory.WATER,
         name_lv="Karstais ūdens", name_ru="Горячая вода", name_en="Hot water",
         unit="m³", decimals=3, icon="🔥", color="#ef4444", sort_order=20,
         max_plausible_consumption=40.0),
    dict(code="electricity", category=MeterCategory.ENERGY,
         name_lv="Elektroenerģija", name_ru="Электроэнергия", name_en="Electricity",
         unit="kWh", decimals=1, icon="⚡", color="#f59e0b", sort_order=30,
         max_plausible_consumption=2000.0),
    dict(code="gas", category=MeterCategory.GAS,
         name_lv="Gāze", name_ru="Газ", name_en="Gas",
         unit="m³", decimals=2, icon="🟦", color="#3b82f6", sort_order=40,
         max_plausible_consumption=500.0),
    dict(code="heat", category=MeterCategory.HEAT,
         name_lv="Siltumenerģija", name_ru="Тепло", name_en="Heat",
         unit="MWh", decimals=3, icon="♨️", color="#f97316", sort_order=50,
         max_plausible_consumption=10.0),
]


def ensure_meter_types(session: Session) -> dict[str, MeterType]:
    existing = {mt.code: mt for mt in session.exec(select(MeterType)).all()}
    for spec in DEFAULT_METER_TYPES:
        if spec["code"] not in existing:
            mt = MeterType(**spec)
            session.add(mt)
            existing[spec["code"]] = mt
    session.commit()
    return {mt.code: mt for mt in session.exec(select(MeterType)).all()}


def _period(offset_months: int) -> str:
    d = date.today().replace(day=1)
    for _ in range(offset_months):
        d = (d - timedelta(days=1)).replace(day=1)
    return f"{d.year:04d}-{d.month:02d}"


def seed_demo(reset: bool = False) -> None:
    init_db()
    with Session(engine) as session:
        types = ensure_meter_types(session)

        # Идемпотентность: если демо-организация уже есть — не дублируем
        org = session.exec(
            select(Organization).where(Organization.slug == "demo-nams")
        ).first()
        if org and not reset:
            ensure_demo_photo_meters(session)
            ensure_demo_houses(session, org, types)
            return

        # --- Организация (управляющий) ------------------------------------ #
        org = Organization(
            slug="demo-nams",
            name="Demo Namu Pārvalde",
            legal_name='SIA "Demo Namu Pārvalde"',
            reg_number="40000000000",
            kind="manager",
            email="info@demonams.lv",
            phone="+371 20000000",
            address="Brīvības iela 1, Rīga",
            brand_color="#0369a1",
            logo_text="Demo Nams",
            reading_day_from=25,
            reading_day_to=5,
            integration_provider="visma_horizon",
            integration_config={"mock": True},
        )
        session.add(org)
        session.commit()
        session.refresh(org)

        # --- Дом ---------------------------------------------------------- #
        building = Building(
            organization_id=org.id,
            name="Māja Nr. 1",
            address="Brīvības iela 1, Rīga, LV-1010",
            external_id="HZ-OBJ-1",
        )
        session.add(building)
        session.commit()
        session.refresh(building)

        # --- Квартиры + счётчики + жители --------------------------------- #
        residents_data = [
            ("12", "resident@demo.lv", "Jānis Bērziņš", [123.456, 87.201]),
            ("15", "anna@demo.lv", "Anna Kalniņa", [201.100, 142.500]),
            ("23", "peteris@demo.lv", "Pēteris Ozols", [55.900, 33.100]),
        ]
        first_unit = None
        for num, email, name, (cold0, hot0) in residents_data:
            unit = Unit(
                building_id=building.id,
                number=num,
                account_number=f"LV-{building.id}-{num}",
                area_m2=52.0,
                residents_count=2,
                external_id=f"HZ-UNIT-{num}",
            )
            session.add(unit)
            session.commit()
            session.refresh(unit)
            if first_unit is None:
                first_unit = unit

            cold = Meter(unit_id=unit.id, meter_type_id=types["cold_water"].id,
                         serial_number=f"AK-{num}-CW", location="Vannas istaba",
                         initial_value=cold0 - 5, external_id=f"HZ-M-{num}-CW",
                         verification_due=date.today() + timedelta(days=400))
            hot = Meter(unit_id=unit.id, meter_type_id=types["hot_water"].id,
                        serial_number=f"AK-{num}-HW", location="Vannas istaba",
                        initial_value=hot0 - 3, external_id=f"HZ-M-{num}-HW",
                        verification_due=date.today() + timedelta(days=400))
            session.add(cold)
            session.add(hot)
            session.commit()
            session.refresh(cold)
            session.refresh(hot)

            # История показаний за 3 прошедших периода
            for i, meter in ((0, cold), (1, hot)):
                base = (cold0 - 5) if i == 0 else (hot0 - 3)
                val = base
                for m in range(3, 0, -1):
                    val = round(val + (3.2 if i == 0 else 1.8), 3)
                    session.add(Reading(
                        meter_id=meter.id, period=_period(m), value=val,
                        consumption=(3.2 if i == 0 else 1.8),
                        reading_date=date.today() - timedelta(days=30 * m),
                        source=ReadingSource.WEB, status=ReadingStatus.SYNCED,
                    ))
            session.commit()

            resident = User(
                organization_id=org.id, email=email, full_name=name,
                password_hash=hash_password("demo1234"),
                role=UserRole.RESIDENT, locale="lv",
                is_verified=True,
            )
            session.add(resident)
            session.commit()
            session.refresh(resident)
            session.add(UnitResident(user_id=resident.id, unit_id=unit.id,
                                     relation="owner"))
            session.commit()

        # --- Реалистичная квартира по образцу реального счёта -------------- #
        ensure_realistic_apartment(session, org, building, types)
        ensure_demo_photo_meters(session)
        ensure_demo_houses(session, org, types)

        # --- Управляющий и суперадмин ------------------------------------- #
        session.add(User(
            organization_id=org.id, email="manager@demo.lv",
            full_name="Māris Vadītājs",
            password_hash=hash_password("demo1234"),
            role=UserRole.MANAGER, locale="lv",
            is_verified=True,
        ))
        session.add(User(
            organization_id=None, email="admin@demo.lv",
            full_name="Platform Admin",
            password_hash=hash_password("demo1234"),
            role=UserRole.SUPERADMIN, locale="lv",
            is_verified=True,
        ))
        session.commit()


def ensure_demo_photo_meters(session: Session) -> None:
    """Keeps the primary demo apartment aligned with the supplied meter photos."""
    resident = session.exec(
        select(User).where(User.email == "resident@demo.lv")
    ).first()
    if not resident:
        return
    link = session.exec(
        select(UnitResident).where(UnitResident.user_id == resident.id)
    ).first()
    if not link:
        return
    meters = session.exec(
        select(Meter).where(Meter.unit_id == link.unit_id)
    ).all()
    cold = next(
        (m for m in meters if m.meter_type and m.meter_type.code == "cold_water"),
        None,
    )
    hot = next(
        (m for m in meters if m.meter_type and m.meter_type.code == "hot_water"),
        None,
    )
    if cold:
        cold.serial_number = "03 6015206"
        cold.location = "Vannas istaba · zils korpuss"
    if hot:
        hot.serial_number = "06 5032991"
        hot.location = "Vannas istaba · sarkans korpuss"
    if cold or hot:
        session.commit()


def ensure_realistic_apartment(
    session: Session, org: Organization, building: Building,
    types: dict[str, MeterType],
) -> None:
    """Идемпотентно создаёт/дополняет реалистичную квартиру по образцу счёта.

    DzĪKS "Ozols-27", Īslīces iela 3, dz. 27: 4 счётчика ХВС + 4 ГВС с реальными
    серийными номерами и датой поверки. Безопасно вызывать при каждом старте:
    создаёт недостающие объекты и до-заполняет историю показаний (для графика
    расхода и §41-среднего), не дублируя существующие данные.
    """
    real_unit = session.exec(
        select(Unit).where(Unit.account_number == "Īs-3-0027")
    ).first()
    if not real_unit:
        real_unit = Unit(
            building_id=building.id, number="27",
            account_number="Īs-3-0027", area_m2=150.20, residents_count=1,
            external_id="HZ-UNIT-27",
        )
        session.add(real_unit)
        session.commit()
        session.refresh(real_unit)

    # Данные из бумажной формы/фото счётчиков. Показания относятся к 01.09.26.
    # Полный номер первого ХВС берём с фотографии; в бумажной форме он сокращён.
    spec = (
        [("03 6015206", 356.1, "cold_water", 3.4, 358.0),
         ("104928", 644.0, "cold_water", 3.4, 641.11),
         ("724228", 501.5, "cold_water", 3.4, 516.411),
         ("797483", 164.2, "cold_water", 3.4, 162.241)]
        + [("083997", 312.9, "hot_water", 2.1, 316.0),
           ("143182", 389.1, "hot_water", 2.1, 385.079),
           ("514058", 636.0, "hot_water", 2.1, 645.9),
           ("252036", 239.6, "hot_water", 2.1, 262.0)]
    )
    ver = date(2029, 3, 18)  # dēr.līdz 18.03.29 со счёта
    for sn, base, tcode, step, form_value in spec:
        mtr = session.exec(
            select(Meter).where(Meter.serial_number == sn,
                                Meter.unit_id == real_unit.id)
        ).first()
        if not mtr and sn == "03 6015206":
            mtr = session.exec(
                select(Meter).where(
                    Meter.serial_number == "015206",
                    Meter.unit_id == real_unit.id,
                )
            ).first()
        if not mtr:
            mtr = Meter(
                unit_id=real_unit.id, meter_type_id=types[tcode].id,
                serial_number=sn, location="Dzīvoklis", initial_value=base,
                verification_due=ver, external_id=f"HZ-M-{sn}")
            session.add(mtr)
            session.commit()
            session.refresh(mtr)
        elif mtr.serial_number != sn:
            mtr.serial_number = sn
            session.commit()

        # До-заполнение истории за 6 периодов, если её ещё нет
        has_readings = session.exec(
            select(Reading).where(Reading.meter_id == mtr.id)
        ).first()
        if not has_readings:
            val = base
            for m in range(6, 0, -1):
                delta = round(step + ((m % 3) - 1) * 0.5, 3)  # небольшая вариация
                val = round(val + delta, 3)
                session.add(Reading(
                    meter_id=mtr.id, period=_period(m), value=val,
                    consumption=delta,
                    reading_date=date.today() - timedelta(days=30 * m),
                    source=ReadingSource.WEB, status=ReadingStatus.SYNCED,
                ))
            session.commit()

        current = session.exec(
            select(Reading).where(
                Reading.meter_id == mtr.id, Reading.period == _period(0)
            )
        ).first()
        if not current:
            previous = session.exec(
                select(Reading)
                .where(Reading.meter_id == mtr.id)
                .order_by(Reading.reading_date.desc(), Reading.id.desc())
            ).first()
            previous_value = previous.value if previous else mtr.initial_value
            session.add(Reading(
                meter_id=mtr.id, period=_period(0), value=form_value,
                consumption=round(form_value - previous_value, 3),
                reading_date=date(2026, 9, 1),
                source=ReadingSource.WEB, status=ReadingStatus.SYNCED,
            ))
            session.commit()

    existing_res = session.exec(
        select(User).where(User.email == "ozols27@demo.lv")
    ).first()
    if not existing_res:
        realres = User(
            organization_id=org.id, email="ozols27@demo.lv",
            full_name="Sergejs Pivčaikins",
            password_hash=hash_password("demo1234"),
            role=UserRole.RESIDENT, locale="lv",
            is_verified=True,
        )
        session.add(realres)
        session.commit()
        session.refresh(realres)
        session.add(UnitResident(user_id=realres.id, unit_id=real_unit.id,
                                 relation="owner"))
        session.commit()


def ensure_demo_extras() -> None:
    """Точечные идемпотентные дополнения к демо-данным на каждом старте.

    Нужно, потому что seed_demo() выходит рано, если демо-организация уже есть
    (постоянная БД). Такие «доводчики» применяют новые демо-объекты к уже
    существующей базе без пере-сева.
    """
    with Session(engine) as session:
        org = session.exec(
            select(Organization).where(Organization.slug == "demo-nams")
        ).first()
        if not org:
            return
        building = session.exec(
            select(Building).where(Building.organization_id == org.id)
        ).first()
        if not building:
            return
        types = {mt.code: mt for mt in session.exec(select(MeterType)).all()}
        if "cold_water" in types and "hot_water" in types:
            ensure_realistic_apartment(session, org, building, types)
            ensure_demo_houses(session, org, types)


def ensure_demo_houses(
    session: Session,
    org: Organization,
    types: dict[str, MeterType],
) -> None:
    """Создаёт отдельный набор для демонстрации массового учёта.

    В наборе пять домов по десять квартир, а в каждой квартире два счётчика
    холодной и два счётчика горячей воды. Объекты имеют стабильные
    ``external_id``, поэтому функция безопасна при каждом старте приложения и
    дополняет только отсутствующие дома, квартиры и счётчики.
    """
    for house_number in range(1, 6):
        external_id = f"DEMO-HOUSE-{house_number}"
        building = session.exec(
            select(Building).where(
                Building.organization_id == org.id,
                Building.external_id == external_id,
            )
        ).first()
        if not building:
            building = Building(
                organization_id=org.id,
                name=f"Demo māja {house_number}",
                address=f"Demo iela {house_number}, Rīga",
                external_id=external_id,
            )
            session.add(building)
            session.commit()
            session.refresh(building)

        for apartment_number in range(1, 11):
            unit_external_id = f"{external_id}-UNIT-{apartment_number:02d}"
            unit = session.exec(
                select(Unit).where(Unit.external_id == unit_external_id)
            ).first()
            if not unit:
                unit = Unit(
                    building_id=building.id,
                    number=str(apartment_number),
                    account_number=(
                        f"DEMO-{house_number:02d}-{apartment_number:02d}"
                    ),
                    area_m2=48.0,
                    residents_count=2,
                    external_id=unit_external_id,
                )
                session.add(unit)
                session.commit()
                session.refresh(unit)

            for meter_index, type_code in (
                (1, "cold_water"),
                (2, "cold_water"),
                (1, "hot_water"),
                (2, "hot_water"),
            ):
                meter_external_id = (
                    f"{unit_external_id}-"
                    f"{'CW' if type_code == 'cold_water' else 'HW'}-{meter_index}"
                )
                exists = session.exec(
                    select(Meter).where(
                        Meter.external_id == meter_external_id,
                        Meter.unit_id == unit.id,
                    )
                ).first()
                if exists:
                    continue
                session.add(
                    Meter(
                        unit_id=unit.id,
                        meter_type_id=types[type_code].id,
                        serial_number=(
                            f"D{house_number:02d}{apartment_number:02d}"
                            f"{'C' if type_code == 'cold_water' else 'H'}{meter_index}"
                        ),
                        location="Vannas istaba",
                        initial_value=0.0,
                        external_id=meter_external_id,
                        verification_due=date.today() + timedelta(days=400),
                    )
                )
            session.commit()


if __name__ == "__main__":
    import sys

    seed_demo(reset="--reset" in sys.argv)
    print("Demo dati sagatavoti. Ieeja: manager@demo.lv / resident@demo.lv (parole: demo1234)")
