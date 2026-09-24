from sqlmodel import Session, func, select

from app.models import Building, Meter, MeterType, Organization, Unit
from app.seed import ensure_demo_houses


def test_ensure_demo_houses_creates_five_houses_with_four_water_meters(
    engine,
):
    with Session(engine) as session:
        org = Organization(
            slug="seed-test-org",
            name="Seed test",
            legal_name="Seed test",
            reg_number="40000000001",
            kind="manager",
            email="seed@test.local",
            address="Test iela 1",
        )
        session.add(org)
        session.commit()
        session.refresh(org)
        types = {}
        for code in ("cold_water", "hot_water"):
            meter_type = MeterType(
                code=code,
                name_lv=code,
                name_ru=code,
                name_en=code,
            )
            session.add(meter_type)
            session.commit()
            session.refresh(meter_type)
            types[code] = meter_type

        ensure_demo_houses(session, org, types)
        ensure_demo_houses(session, org, types)

        buildings = session.exec(
            select(Building).where(Building.organization_id == org.id)
        ).all()
        units = session.exec(
            select(Unit).where(Unit.building_id.in_([b.id for b in buildings]))
        ).all()
        meters = session.exec(
            select(Meter).where(Meter.unit_id.in_([u.id for u in units]))
        ).all()

        assert len(buildings) == 5
        assert len(units) == 50
        assert len(meters) == 200
        assert session.exec(select(func.count(Meter.id))).one() == 200
