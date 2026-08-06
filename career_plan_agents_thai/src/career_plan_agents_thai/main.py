from career_plan_agents_thai.crew import CareerPlanAgents


def run():
    inputs = {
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

    result = CareerPlanAgents().crew().kickoff(inputs=inputs)
    print(result)


if __name__ == "__main__":
    run()
