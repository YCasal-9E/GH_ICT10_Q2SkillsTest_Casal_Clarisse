from pyscript import display, document, HTML
def show_clubs(e):
    clubs = {
        "Math Club": {
            "Description": "A club for students who enjoy solving challenging math problems, preparing for math competitions, and exploring advanced mathematical concepts.",
            "Meeting Time": "Every Monday 2:30-4:00 PM",
            "Location": "Room 711",
            "Club Moderator": "Mr. Veracion",
            "Number of Members": 30
        },
        "Science Club": {
            "Description": "Hands-on experiments, science fair projects, environmental studies, and STEM-based challenges for curious thinkers.",
            "Meeting Time": "Every Tuesday 3:00–5:30 PM",
            "Location": "Science Lab",
            "Club Moderator": "Mr. Castro",
            "Number of Members": 25
        },
        "Theatre Club": {
            "Description": "A club for students passionate about acting, directing, script writing, stage design, and live performance production.",
            "Meeting Time": "Every Wednesday 2:00–4:30 PM",
            "Location": "School Auditorium",
            "Club Moderator": "Ms. Chenoweth",
            "Number of Members": 25
        },
        "Robotics": {
            "Description": "Students design, build, and program robots for competitions while enhancing skills in coding and teamwork.",
            "Meeting Time": "Every Thursday 3:30–5:00 PM",
            "Location": "Room 607",
            "Club Moderator": "Ms. Pasco",
            "Number of Members": 18
        },
        "Volleyball Varsity": {
            "Description": "A club for students interested in learning volleyball skills, participating in team drills, and even a chance to compete against other professional teams.",
            "Meeting Time": "Every Friday 2:30–5:00 PM",
            "Location": "School Gym",
            "Club Moderator": "Ms. Lynch",
            "Number of Members": 30
        },
        "Basketball Varsity": {
            "Description": "Students practice basketball fundamentals, develop teamwork, and participate in school tournaments.",
            "Meeting Time": "Every Monday 2:00–5:00 PM",
            "Location": "School Gym",
            "Club Moderator": "Mr. Tatum",
            "Number of Members": 30
        }
    }

    selected = document.getElementById("club-select").value


    info = clubs[selected]
    output = f"""
        <h4>{selected}</h4>
        <p><b>Description:</b> {info['Description']}</p>
        <p><b>Meeting Time:</b> {info['Meeting Time']}</p>
        <p><b>Location:</b> {info['Location']}</p>
        <p><b>Club Moderator:</b> {info['Club Moderator']}</p>
        <p><b>Number of Members:</b> {info['Number of Members']}</p>
    """
    display(HTML(output), target="diva2", append=False)

