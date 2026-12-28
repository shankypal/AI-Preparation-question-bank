from trulens.apps.app import TruApp
from trulens.core.otel.instrument import instrument
from trulens.core.session import TruSession

class Policy:
    @instrument()
    def answer(self, question: str) -> str:
        return "Return within 30 days."

session = TruSession()
app = Policy()
recorder = TruApp(app, app_name="Policy", app_version="v1")
with recorder:
    print(app.answer("Return window?"))
