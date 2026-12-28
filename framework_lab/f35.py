import os
from deepeval import assert_test
from deepeval.metrics import AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase

case = LLMTestCase(input="How long can I return an item?",
                   actual_output="You have 30 days to return it.")
metric = AnswerRelevancyMetric(threshold=0.8, model=os.environ["MODEL"])
assert_test(case, [metric])
