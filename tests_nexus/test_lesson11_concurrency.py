"""Lesson 11: concurrent grading claims on two PostgreSQL sessions."""
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from threading import Barrier

from sqlalchemy import select, text

from app.nexus.db import transaction
from app.nexus.jobs import claim_due_submissions
from app.nexus.models import Assignment, Submission, now
from test_business import assignment


def test_two_schedulers_claim_submission_once(system):
    request, run, _ = system
    work = assignment(request)
    assert request("teacher_a", "POST", f"/assignments/{work['id']}/publish").status_code < 300
    run()
    paper = next(p for p in request("student_a1", "GET", "/papers").json
                 if p["assignment_id"] == work["id"])
    assert request("student_a1", "POST", f"/papers/{paper['id']}/submit",
                   json={"answer": "最终答案 1"}).status_code == 200

    with transaction() as db:
        db.get(Assignment, work["id"]).deadline = now() - timedelta(seconds=1)
        sub_id = db.scalar(select(Submission.id).where(Submission.paper_id == paper["id"]))

    barrier = Barrier(2)

    def claim():
        with transaction() as db:
            pid = db.scalar(text("SELECT pg_backend_pid()"))
            db.execute(text("SET LOCAL lock_timeout = '5s'"))
            barrier.wait(timeout=10)
            return pid, claim_due_submissions(db, "A")

    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(lambda _: claim(), range(2)))
    assert len({pid for pid, _ in results}) == 2
    assert sorted(ids for _, ids in results) == [[], [sub_id]]
    with transaction() as db:
        assert db.get(Submission, sub_id).state == "queued"
