from string import Template

def messages(ticket: str):
    if not ticket.strip():
        raise ValueError("missing ticket")
    return [{"role":"system","content":"Classify the ticket."},
            {"role":"user","content":Template("Ticket: $ticket").substitute(ticket=ticket)}]

print(messages("Order {id}")[1]["content"])
