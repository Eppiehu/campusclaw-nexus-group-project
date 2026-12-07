"""Seed two fictional lectures in a disposable CI database."""
import hashlib
import os

from sqlalchemy import select
from sqlalchemy.engine import make_url

from app.nexus.db import transaction
from app.nexus.models import Material, MaterialVersion, User


def main():
    url = make_url(os.environ["NEXUS_DATABASE_URL"])
    if (url.host, url.database) != ("127.0.0.1", "nexus_demo_ci"):
        raise SystemExit("Use the dedicated loopback demo database.")
    with transaction() as db:
        for klass, title, body in (
            ("A", "光合作用课堂讲义", "# 光合作用\n植物利用光能将二氧化碳和水转化为有机物，并释放氧气。"),
            ("B", "B 班实验讲义", "# B 班专用\n这是一份虚构实验材料。"),
        ):
            teacher_id = db.scalar(select(User.id).where(User.username == f"teacher_{klass.lower()}"))
            material = Material(class_id=klass, owner_id=teacher_id, title=title)
            db.add(material)
            db.flush()
            version = MaterialVersion(material_id=material.id, class_id=klass, number=1,
                                      state="active", content=body,
                                      sha256=hashlib.sha256(body.encode()).hexdigest())
            db.add(version)
            db.flush()
            material.active_version_id = version.id


if __name__ == "__main__":
    main()
