# System design practice files

Open AI-System-Design-Bank.html in the parent folder for offline study. Choose Interview mode to hide the solution while practicing. The Markdown bank includes editable Mermaid diagrams. Open any case-NN.mmd file with a Mermaid renderer for a separate diagram. Links to reference documentation require internet access.

The optional calculator uses Python 3.10 or later and the standard library. Run these commands in this folder.

```sh
python size.py
python size.py --case 12 --peak-factor 1.5
```

The second command models 225 inference requests/s with an eight-second mean duration, or 1,800 requests in flight. Adjust workloads.json to experiment with other assumptions. This affects the calculator only. The guide retains its original worked examples.

The peak multiplier changes the busy interval only. The availability budget uses 30 days of fixed eligible traffic. In-flight work estimates presume stable queues and fixed mean service plus waiting time. An overloaded service needs a queue model or a load test.
