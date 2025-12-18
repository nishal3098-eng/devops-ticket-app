from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import csv, io

from .db import Base, engine, get_db
from .models import Ticket

Base.metadata.create_all(bind=engine)

app = FastAPI(title="DevOps Ticket App")
templates = Jinja2Templates(directory="app/templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request, db: Session = Depends(get_db)):
    tickets = db.query(Ticket).all()
    return templates.TemplateResponse("index.html", {"request": request, "tickets": tickets})

@app.post("/tickets")
def create_ticket(
    title: str = Form(...),
    requester: str = Form(...),
    issue_type: str = Form(...),
    priority: str = Form(...),
    db: Session = Depends(get_db),
):
    t = Ticket(
        title=title,
        requester=requester,
        issue_type=issue_type,
        priority=priority,
        status="Open"
    )
    db.add(t)
    db.commit()
    return RedirectResponse(url="/", status_code=303)

@app.get("/export/all.csv")
def export_all(db: Session = Depends(get_db)):
    tickets = db.query(Ticket).all()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "Title", "Requester", "Type", "Priority", "Status"])

    for t in tickets:
        writer.writerow([t.id, t.title, t.requester, t.issue_type, t.priority, t.status])

    output.seek(0)
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=tickets_all.csv"},
    )


@app.get("/health")
def health():
    return {"status": "ok"}
