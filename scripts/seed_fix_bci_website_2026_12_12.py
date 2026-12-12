"""Website link fix (2026-12-12): the school's site bcischool.sch.id showed injected casino spam when fetched on 2026-12-11,
so the record now links the foundation's official PMB portal instead (https://pmb.ypbic.or.id/unit/SMP). No fee data changes.
"""
from seedlib import *

ensure_school("budi-cendekia-islamic-school-depok", name="Budi Cendekia Islamic School Depok", city="Depok",
              levels=["SMP"], website="https://pmb.ypbic.or.id/unit/SMP")
