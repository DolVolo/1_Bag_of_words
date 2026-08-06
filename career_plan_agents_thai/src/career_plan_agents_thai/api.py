"""REST API wrapper around the Thai Career Plan crew.

Run:
    uv run serve
    # or: uv run uvicorn career_plan_agents_thai.api:app --reload

Then POST http://localhost:8000/career-plan  (empty body {} uses the sample inputs),
or open web/index.html in a browser to try it from a simple frontend.
The report is returned in Thai (ภาษาไทย).
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from career_plan_agents_thai.crew import CareerPlanAgents

# Sample inputs (same as main.py) — used as defaults so an empty request still runs.
SAMPLE_INPUTS = {
    "learner_profile": (
        "นักศึกษาสาขาวิทยาการคอมพิวเตอร์ มีทักษะพื้นฐานด้าน Python, HTML, "
        "JavaScript และฐานข้อมูล สนใจประกอบอาชีพนักพัฒนาซอฟต์แวร์ "
        "แต่ยังต้องพัฒนาด้านประสบการณ์ทำโปรเจกต์จริง การทำงานเป็นทีม "
        "การใช้ Git/GitHub และการออกแบบระบบ"
    ),
    "target_career": "นักพัฒนาซอฟต์แวร์ (Software Developer)",
    "self_assessment": (
        "Python 3/5, HTML 3/5, JavaScript 2/5, ฐานข้อมูล 2/5, "
        "Git/GitHub 1/5, การพัฒนาเว็บ 2/5, วิศวกรรมซอฟต์แวร์ 2/5, "
        "การออกแบบระบบ 1/5, การแก้ปัญหา 3/5, การทำงานเป็นทีม 3/5, การสื่อสาร 3/5"
    ),
    "required_qualifications": (
        "การเขียนโปรแกรมด้วย Python หรือ JavaScript, ความรู้ด้านฐานข้อมูล, "
        "การใช้ Git/GitHub, การพัฒนาเว็บแอปพลิเคชัน, ความเข้าใจวงจรการพัฒนา "
        "ซอฟต์แวร์ (SDLC), การแก้ปัญหา, การออกแบบระบบเบื้องต้น, "
        "การทำงานเป็นทีม, การสื่อสาร และทักษะการพัฒนาโปรเจกต์ในสถานการณ์จริง"
    ),
}


class CareerPlanRequest(BaseModel):
    """All fields optional — omitted fields fall back to the sample inputs."""

    learner_profile: str = SAMPLE_INPUTS["learner_profile"]
    target_career: str = SAMPLE_INPUTS["target_career"]
    self_assessment: str = SAMPLE_INPUTS["self_assessment"]
    required_qualifications: str = SAMPLE_INPUTS["required_qualifications"]


app = FastAPI(title="Career Plan Agents API (Thai)", version="1.0.0")

# Dev CORS: allow a browser frontend (e.g. Quasar on :9000) to call this API.
# Tighten allow_origins to your real frontend URL in production.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/career-plan")
def career_plan(req: CareerPlanRequest):
    """Run the crew with the given inputs and return the final report (in Thai).

    Note: this runs the full 4-agent crew synchronously, so the request takes
    ~1 minute with Gemini flash-lite (longer with Ollama local).
    """
    result = CareerPlanAgents().crew().kickoff(inputs=req.model_dump())
    return {"report": str(result)}


def main():
    import uvicorn

    uvicorn.run("career_plan_agents_thai.api:app", host="0.0.0.0", port=8000, reload=False)


if __name__ == "__main__":
    main()
