from pyscript import display, document
import numpy as np 
import logging
logger = logging.getLogger('matplotlib')
logger.setLevel(logging.ERROR)
import matplotlib.pyplot as plt 
# Absence List
absences_list = [0, 0, 0, 0, 0]

def submit_attendance(e):
    # Day List
    days_list = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    # Getting the elements from the HTML
    selected_day = document.getElementById("day-select").value
    absence_input = int(document.getElementById("absences").value)
    day_index = days_list.index(selected_day)
    absences_list[day_index] = absence_input
    # Clears the other graph
    plt.clf()
    np_days = np.array(days_list)
    np_absences = np.array(absences_list)
    plt.title('Weekly Attendance (Absences)')
    # Create Plot
    plt.plot(np_days, np_absences, marker='o')
    # Plot the X and Y positions of the point
    plt.xlabel('Day')
    plt.ylabel('Number of Absences')
    plt.grid(True)
    plt.show()