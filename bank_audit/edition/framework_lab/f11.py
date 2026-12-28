import os, dspy
dspy.configure(lm=dspy.LM(os.environ["MODEL"]))
examples = [dspy.Example(ticket=t, label=y).with_inputs("ticket")
            for t,y in [("Cannot sign in","login"), ("Charged twice","billing")]]
def score(example, pred, trace=None):
    return pred.label.strip().lower() == example.label
opt = dspy.BootstrapFewShot(metric=score, max_bootstrapped_demos=1, max_labeled_demos=1)
program = opt.compile(dspy.Predict("ticket -> label"), trainset=examples)
print(program(ticket="Duplicate charge").label)
