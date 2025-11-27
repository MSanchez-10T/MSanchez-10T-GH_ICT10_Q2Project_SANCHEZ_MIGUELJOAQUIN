# Defining Dictionaries and creating checkboxes to generate more detailed information for school clubs & organizations 
from pyscript import display, document  # type:ignore



   #  Creating dictonaries to encode club information
def club1(e):
    club1 = {
        "name": "Dead Poets Society",
        "description": "A club for students who are intrested in the mediums of english and philosophy. Broaden your insights and engage in meaninful discussions about poetry and philosophical ideals",
        'meeting_time': "Fridays at 3 pm",
        "location": "room 510",
        "club_moderator": "Mr. Enriquez",
        "number_of_members": 40,
    }
    # clears all entries 
    document.getElementById("output").innerHTML = ""
    document.getElementById("info").innerHTML = ""
    
    # Displays club informayion using f strings 
    display(f'Club name: ', target="info") 
    display(f'Description: ', target="info")
    display(f'Meeting time: ', target="info")
    display(f'Location: ', target="info")
    display(f'Club moderator: ', target="info")
    display(f'# of members: ', target="info")
    
    display(f'{club1['name']}', target="output")
    display(f'{club1['description']}', target="output")
    display(f'{club1['meeting_time']}', target="output")
    display(f'{club1['location']}', target="output")
    display(f'{club1['club_moderator']}', target="output")
    display(f'{club1['number_of_members']}', target="output")
    
    #  Creating dictonaries to encode club information
def club2(e):
    club2 = {
        "name": "Multi Media Arts Club",
        "description": "A club for students passionate about communication and the arts. Explore different mediums of art such as journalism, communications, public speaking and traditional art forms",
        'meeting_time': "Wednesdays at 4 pm",
        "location": "Room 567",
        "club_moderator": "Mr. Sanchez",
        "number_of_members": 65,
    }
    
    # clears previously generated outputs
    document.getElementById("output").innerHTML = ""
    document.getElementById("info").innerHTML = ""
    
    # Displays club informayion using f strings 
    display(f'Club name: ', target="info")
    display(f'Description: ', target="info")
    display(f'Meeting time: ', target="info")
    display(f'Location: ', target="info")
    display(f'Club moderator: ', target="info")
    display(f'# of members: ', target="info")
    
    display(f'{club2['name']}', target="output")
    display(f'{club2['description']}', target="output")
    display(f'{club2['meeting_time']}', target="output")
    display(f'{club2['location']}', target="output")
    display(f'{club2['club_moderator']}', target="output")
    display(f'{club2['number_of_members']}', target="output")
    

    #  Creating dictonaries to encode club information
def club3(e):
    club3 = {
        "name": "Music Ensemble",
        "description": "A club for students who are intrested in the performative and mechanical mediums of music. Join in on our choir or band",
        'meeting_time': "Tuesdays at 5 pm",
        "location": "Room 104",
        "club_moderator": "Mr. Abdullah",
        "number_of_members": 79,
    }
    
     # clears previously generated outputs
    document.getElementById("output").innerHTML = ""
    document.getElementById("info").innerHTML = ""
    

     # Displays club informayion using f strings 
    display(f'Club name: ', target="info")
    display(f'Description: ', target="info")
    display(f'Meeting time: ', target="info")
    display(f'Location: ', target="info")
    display(f'Club moderator: ', target="info")
    display(f'# of members: ', target="info")
    
    display(f'{club3['name']}', target="output")
    display(f'{club3['description']}', target="output")
    display(f'{club3['meeting_time']}', target="output")
    display(f'{club3['location']}', target="output")
    display(f'{club3['club_moderator']}', target="output")
    display(f'{club3['number_of_members']}', target="output")
