from . import auth, onboarding, assessments, schedule, focus, portal

all_routers = [
    auth.router,
    onboarding.router,
    assessments.router,
    schedule.router,
    focus.router,
    portal.router,
]
