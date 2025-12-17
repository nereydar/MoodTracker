import os.path
import datetime 
import csv 
import tabulate
import sys
import pandas as pd
import matplotlib.pyplot as plt

def main(): 
    if os.path.isfile('mood.csv') == False:
        with open("mood.csv", mode="w") as mood_csv:
            writer=csv.writer(mood_csv)
            writer.writerow(["Date","Mood"])

    option = menu()
   

    if option == 1:
        date = get_date()
        mood = get_mood() 
        with open("mood.csv", mode="a") as mood_csv:
            writer=csv.writer(mood_csv) 
            writer.writerow([date,mood]) 
        print("Mood successfully logged.")
        
    if option == 2: 
        mood_analysis()

"""This function creates the menu and shows 2 options"""
def menu():
    menu =[[1,"Input Mood"],[2,"Get Analysis"]] 
    print(tabulate.tabulate(menu, tablefmt="double_grid")) 
    while True:
        try:
            option = int(input("What would you like to do? "))

            if option == 1 or option == 2:
                return option
            else:
                print("Please enter a number from the menu.")
        except: 
            print("Please enter a number from the menu.")
        

"""This function gets the current date"""
def get_date(): 
    currentdate =datetime.date.today()
    return currentdate 
    
"""This function shows the Mood options from 1 - 5"""
def get_mood(): 
    mood_menu =[[1,"Very Unpleasant"],[2,"Unpleasant"],[3,"Neutral"],[4,"Pleasant"],[5,"Very Pleasant"]]
    print(tabulate.tabulate(mood_menu, tablefmt="double_grid"))
    while True:
        try:
            mood = int(input("How are you feeling? ")) 
            
            if 1<= mood <=5: 
               
                return mood
            else:
                print("Please enter a number from the menu")
        except:
            print("Please enter a number from the menu") 
            
"""This function reads the CSV to get an analysis"""
def mood_analysis():
    df = pd.read_csv('mood.csv')
    most = df['Mood'].mode() 
    most_mood= int(most[0])
    mood_written = check_mood(most_mood)
    print(f"Your most logged mood is {mood_written}")
    labels = {
            1: "Very Unpleasant", 
            2: "Unpleasant", 
            3: "Neutral",
            4: "Pleasant",
            5: "Very Pleasant"
            }

    df['Mood'].replace(labels).value_counts().plot.pie(autopct="%1.1f%%",ylabel="")
    plt.show()
    
 
"""This function uses match-case to return the Mood in the form of a string"""
def check_mood(x):
    match x:
        case 1:
            return "Very Unpleasant"
        case 2:
            return "Unpleasant"
        case 3:
            return "Neutral"
        case 4:
            return "Pleasant"
        case 5:
            return "Very Pleasant"


if __name__ == "__main__":
    main()