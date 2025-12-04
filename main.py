from pyscript import document, display

# Club data
club_info = {"science" : {
    'Club': 'Science Club',
    'Description': 'A club for students who are interested in the field of science and want to explore various scientific concepts.',
    'Meeting Time': 'Tuesdays at 3pm-4pm, Fridays at 2pm-3pm',
    'Location': 'Room 404',
    'Club Moderator': 'Ms. Jameeelyn Maramag',
    'Number of Members': 18
},
"math" : {
    'Club': 'Math Club',
    'Description': 'A club for students who are interested in mathematics and problem solving.',
    'Meeting Time': 'Mondays at 2:30pm to 4:30pm',
    'Location': 'Room 404',
    'Club Moderator': 'Mr. Nichol Gabuya',
    'Number of Members': 16
},

"ss" : {
    'Club': 'Social Studies Club',
    'Description': 'A club for students who are interested in history, geography and social sciences.',
    'Meeting Time': 'Tuesdays and Thursdays at 3pm to 4pm',
    'Location': 'Room 410',
    'Club Moderator': 'Mr. Robert Lim',
    'Number of Members': 21
},

"cocc" : {
    'Club': 'Cadet Officer Candidate Course',
    'Description': 'A course/club focused on leadership and basic cadet training.',
    'Meeting Time': 'Wednesdays at 2:30pm to 4:30pm',
    'Location': 'Quadrangle/Theatro Preciosa/4th Floor',
    'Club Moderator': 'SSgt Jemima David, PA (Res)',
    'Number of Members': 24
},

"glee" : {
    'Club': 'Glee Club',
    'Description': 'A choir/performing club for students who enjoy singing.',
    'Meeting Time': 'Mondays and Fridays at 3pm to 4pm',
    'Location': 'HS Music Room',
    'Club Moderator': 'Mr. Denver Martin',
    'Number of Members': 28
},

"dance" : {
    'Club': 'Dance Club',
    'Description': 'A club for students who enjoy dance and choreography.',
    'Meeting Time': 'Tuesdays at 3pm to 5pm',
    'Location': 'Theatro Preciosa',
    'Club Moderator': 'Mr. Alfred Cases',
    'Number of Members': 'N/A'
},

"clubs_map" : {
    'science': 'science',
    'math': 'math',
    'ss': 'ss',
    'cocc': 'cocc',
    'glee': 'glee',
    'dance': 'dance',
}}




def show_club_information (e):
    document.getElementById('output').value
    select_club = document.getElementById('club_select').value
    info = get.club_info(select_club, club_info[""])
    display(f"Club : "", target='club_info')

       
    


    




