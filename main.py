#Homework 2: Chicago Traffic Camera Analysis
#By Ilyan Pang(UIN 671831379)
#9/14/2026 CS341
#Analyzing Chicago traffic camera databases through python + sql

import sqlite3
import matplotlib.pyplot as plt
import datetime

def main():

    #Finding numbers for initial data, red cameras
    dbConn = sqlite3.connect("chicago-traffic-cameras.db")
    dbCursor = dbConn.cursor()
    sqlDates = "SELECT MIN(RedViolations.Violation_date), MAX(RedViolations.Violation_date) FROM RedViolations JOIN SpeedViolations ON RedViolations.Violation_date = SpeedViolations.Violation_date;"
    redSql = "SELECT Count(DISTINCT RedCameras.Camera_ID), Count(RedCameras.Camera_ID), SUM(RedViolations.Num_Violations) FROM RedCameras JOIN RedViolations ON RedCameras.Camera_ID = RedViolations.Camera_ID;"
    speedSql = "SELECT Count(DISTINCT SpeedCameras.Camera_ID),  Count(SpeedCameras.Camera_ID), SUM(SpeedViolations.Num_Violations) FROM SpeedCameras JOIN SpeedViolations ON SpeedCameras.Camera_ID = SpeedViolations.Camera_ID;"

    dbCursor.execute(sqlDates)
    dates = dbCursor.fetchone()

    dbCursor.execute(redSql)
    redData = dbCursor.fetchone()

    dbCursor.execute(speedSql)
    speedData = dbCursor.fetchone()

    #Finding numbers for initial data, speed cameras

    #Initial print statement
    print("Project 2: Chicago Traffic Camera Analysis")
    print("CS 341, Fall 2026\n")
    print("This application allows you to analyze various")
    print("aspects of the Chicago traffic camera database.\n")
    print("General Statistics:")
    print("  Number of Red Light Cameras: " + f"{redData[0]:,}")
    print("  Number of Speed Cameras: " + f"{speedData[0]:,}")
    print("  Number of Red Light Camera Violation Entries: " + f"{redData[1]:,}")
    print("  Number of Speed Camera Violation Entries: " + f"{speedData[1]:,}")
    print("  Range of Dates in the Database: " + str(dates[0]) + " - " + str(dates[1]))
    print("  Total Number of Red Light Camera Violations: " + f"{redData[2]:,}")
    print("  Total Number of Speed Camera Violations: " + f"{speedData[2]:,}" + "\n")

    #Initial display of main menu
    runLoop = True
    printMain()
    userInput = input()
    print("Your choice --> ")
    if userInput == "x":
        print("Exiting program.")
        runLoop = False

    #Main loop, allow users to type in menu options until quit is requested
    while runLoop:
        if userInput == "1":
            interName(dbCursor)
        elif userInput == "2":
            interCams(dbCursor)
        elif userInput == "3":
            dateVio(dbCursor)
        elif userInput == "4":
            numCamsInter(dbCursor)
        elif userInput == "5":
            numVioByYear(dbCursor)
        elif userInput == "6":
            numVioYearID(dbCursor)
        elif userInput == "7":
            vioMonthIDYear(dbCursor)
        elif userInput == "8":
            compareVioYear(dbCursor)
        elif userInput == "9":
            findStreetCam(dbCursor)
        elif userInput == "x":
            runLoop = False
            print("Exiting program.")
            exit()
        else:
            print("Error, unknown command, try again...\n")

        printMain()
        userInput = input()
        print("Your choice --> ")

#input: None
#output: None
#purpose: Printing the main menu including options
def printMain():
    print("Select a menu option: ")
    print("  1. Find an intersection by name")
    print("  2. Find all cameras at an intersection")
    print("  3. Percentage of violations for a specific date")
    print("  4. Number of cameras at each intersection")
    print("  5. Number of violations at each intersection, given a year")
    print("  6. Number of violations by year, given a camera ID")
    print("  7. Number of violations by month, given a camera ID and year")
    print("  8. Compare the number of red light and speed violations, given a year")
    print("  9. Find cameras located on a street")
    print("or x to exit the program.")

#input: sql variable dbCursor
#output: None
#purpose: Finding intersection by name and printing
def interName(dbCursor):
    userIntersection = input("Enter the name of the intersection to find (wildcards _ and " + "%" + " allowed): \n")
    interNameSql = "SELECT Intersections.intersection_id, Intersections.intersection FROM Intersections WHERE intersection LIKE ? ORDER BY Intersections.intersection ASC;"
    dbCursor.execute(interNameSql, (userIntersection,))
    interArr = dbCursor.fetchall()
    if interArr == []:
        print("No intersections matching that name were found.\n")
    else:
        for row in interArr:
            print(str(row[0]) + " : " + str(row[1]))
        print("\n")

#input: sql variable dbCursor
#output: None
#purpose: Printing all cameras at an intersection based on user input
def interCams(dbCursor):
    userIntersection = input("Enter the name of the intersection (no wildcards allowed): \n")
    redInterCamsSql = "SELECT RedCameras.camera_id, RedCameras.address FROM RedCameras JOIN Intersections ON RedCameras.Intersection_ID = Intersections.Intersection_ID WHERE Intersections.Intersection LIKE ?;"
    dbCursor.execute(redInterCamsSql, (userIntersection,))

    redInterCamsArr = dbCursor.fetchall()
    if redInterCamsArr == []:
        print("No red light cameras found at that intersection.\n")
    else:
        print("Red Light Cameras:")
        for row in redInterCamsArr:
            print("   " + str(row[0]) + " : " + str(row[1]))
        print("\n")

    speedInterCamsSql = "SELECT SpeedCameras.camera_id, SpeedCameras.address FROM SpeedCameras JOIN Intersections ON SpeedCameras.Intersection_ID = Intersections.Intersection_ID WHERE Intersections.Intersection LIKE ?;"
    dbCursor.execute(speedInterCamsSql, (userIntersection,))
    speedInterCamsArr = dbCursor.fetchall()
    if speedInterCamsArr == []:
        print("No speed cameras found at that intersection.\n")
    else:
        print("Speed Cameras:")
        for row2 in speedInterCamsArr:
            print("   " + str(row2[0]) + " : " + str(row2[1]))
        print("\n")
    
#input: sql variable dbCursor
#output: None
#purpose: Finding red camera, speed camera, and total violations per user entered date
def dateVio(dbCursor):
    userDate = input("Enter the date that you would like to look at (format should be YYYY-MM-DD): \n")
    redDateVioSql = "SELECT SUM(RedViolations.num_violations) AS Totals FROM RedViolations WHERE RedViolations.violation_date LIKE ? ORDER BY Totals DESC;"
    dbCursor.execute(redDateVioSql, (userDate,))
    redDateVioArr = dbCursor.fetchone()

    speedDateVioSql = "SELECT SUM(SpeedViolations.num_violations) AS Totals FROM SpeedViolations WHERE SpeedViolations.violation_date LIKE ? ORDER BY Totals DESC;"
    dbCursor.execute(speedDateVioSql, (userDate,))
    speedDateVioArr = dbCursor.fetchone()

    if (redDateVioArr[0] == None) and (speedDateVioArr[0] == None):
        print("No violations on record for that date.")
    else:
        redNum = redDateVioArr[0]
        speedNum = speedDateVioArr[0]
        total = redNum + speedNum
        redPercent = redNum / total * 100
        speedPercent = speedNum / total * 100
        print("Number of Red Light Violations: " + f"{redNum:,} " + f"({redPercent:.3f}%)")
        print("Number of Speed Violations: " + f"{speedNum:,} " + f"({speedPercent:.3f}%)")
        print("Total Number of Violations: " + f"{total:,}")

#input: sql variable dbCursor
#output: None
#purpose: Finds number of red light and speed cameras per each intersection, with the percentage each makes up of total red light and speed cameras in the city respectively
def numCamsInter(dbCursor):
    redCamsSql = "SELECT Intersections.Intersection, Intersections.Intersection_ID, COUNT(*) AS intCount FROM Intersections JOIN RedCameras ON Intersections.Intersection_ID = RedCameras.intersection_ID GROUP BY RedCameras.Intersection_ID ORDER BY intCount DESC;"
    speedCamsSql = "SELECT Intersections.Intersection, Intersections.Intersection_ID, COUNT(*) AS intCount FROM Intersections JOIN SpeedCameras ON Intersections.Intersection_ID = SpeedCameras.intersection_ID GROUP BY SpeedCameras.Intersection_ID ORDER BY intCount DESC;"

    dbCursor.execute(redCamsSql)
    redDataArr = dbCursor.fetchall()

    dbCursor.execute(speedCamsSql)
    speedDataArr = dbCursor.fetchall()

    redNum = 0
    for num in redDataArr:
        redNum += num[2]

    speedNum = 0
    for num2 in speedDataArr:
        speedNum += num2[2]

    print("Number of Red Light Cameras at Each Intersection")
    for row in redDataArr:
        redPer = row[2] / redNum * 100
        print("  " + str(row[0]) + " (" + str(row[1]) + ") : " +  str(row[2]) + " " + f"({redPer:.3f}%)")
    print("\n")

    print("Number of Speed Cameras at Each Intersection")
    for row2 in speedDataArr:
        speedPer = row2[2] / speedNum * 100
        print("  " + str(row2[0]) + " (" + str(row2[1]) + ") : " +  str(row2[2]) + " " + f"({speedPer:.3f}%)")
    print("\n")

#input: sql variable dbCursor
#output: None
# #purpose: Finds total red light and speed camera violations per intersection per year given by user input. Also includes percentage of total red light or speed camera violations that year by intersection
def numVioByYear(dbCursor):
    userYear = input("Enter the year that you would like to analyze: \n")
    redYearSql = "SELECT Intersections.Intersection, Intersections.Intersection_ID, SUM(RedViolations.Num_Violations) AS Violations, strftime('%Y', RedViolations.Violation_date) AS Year FROM Intersections JOIN RedCameras ON Intersections.Intersection_ID = RedCameras.Intersection_ID JOIN RedViolations ON RedCameras.Camera_ID = RedViolations.Camera_ID WHERE Year LIKE ? GROUP BY Intersections.Intersection_ID ORDER BY Violations DESC"
    dbCursor.execute(redYearSql, (userYear,))
    redYearArr = dbCursor.fetchall()

    speedYearSql = "SELECT Intersections.Intersection, Intersections.Intersection_ID, SUM(SpeedViolations.Num_Violations) AS Violations, strftime('%Y', SpeedViolations.Violation_date) AS Year FROM Intersections JOIN SpeedCameras ON Intersections.Intersection_ID = SpeedCameras.Intersection_ID JOIN speedViolations ON SpeedCameras.Camera_ID = speedViolations.Camera_ID  WHERE Year LIKE ? GROUP BY Intersections.Intersection_ID ORDER BY Violations DESC"
    dbCursor.execute(speedYearSql, (userYear,))
    speedYearArr = dbCursor.fetchall()

    print("Number of Red Light Violations at Each Intersection for " + userYear)

    if (redYearArr == []):
        print("No red light violations on record for that year.\n")
    else:
        totalRed = 0
        for num in redYearArr:
            totalRed += num[2]

        for row in redYearArr:
            redPer = row[2] / totalRed * 100
            print("  " + str(row[0]) + " (" + str(row[1]) + ") : " + f"{row[2]:,}" + " (" + f"{redPer:.3f}%)")
        print("Total Red Light Violations in " + userYear + " : " + f"{totalRed:,}")

        print("\n")

    print("Number of Speed Violations at Each Intersection for " + userYear)

    if (speedYearArr == []):
        print("No speed violations on record for that year.\n")
    else:
        totalSpeed = 0
        for num2 in speedYearArr:
            totalSpeed += num2[2]

        for row2 in speedYearArr:
            speedPer = row2[2] / totalSpeed * 100
            print("  " + str(row2[0]) + " (" + str(row2[1]) + ") : " + f"{row2[2]:,}" + " (" + f"{speedPer:.3f}%)")
        print("Total Speed Violations in " + userYear + " : " + f"{totalSpeed:,}")

    print("\n")

#input: sql variable dbCursor
#output: None
#purpose: Given Camera ID, finds number of violations recorded by that camera per year
def numVioYearID(dbCursor):
    userCamID = input("Enter a camera ID: \n")
    redSql = "SELECT strftime('%Y', RedViolations.Violation_date) as Year, SUM(RedViolations.Num_Violations) FROM RedCameras JOIN RedViolations ON RedCameras.Camera_ID = RedViolations.Camera_ID WHERE RedCameras.Camera_ID LIKE ? GROUP BY Year ORDER BY Year ASC;"
    dbCursor.execute(redSql, (userCamID,))
    redArr = dbCursor.fetchall()

    speedSql = "SELECT strftime('%Y', SpeedViolations.Violation_date) as Year, SUM(SpeedViolations.Num_Violations) FROM SpeedCameras JOIN SpeedViolations ON SpeedCameras.Camera_ID = SpeedViolations.Camera_ID WHERE SpeedCameras.Camera_ID LIKE ? GROUP BY Year ORDER BY Year ASC;"
    dbCursor.execute(speedSql, (userCamID,))
    speedArr = dbCursor.fetchall()

    if (redArr != []):
        vioYearPlot(redArr, userCamID)
    elif (speedArr != []):
        vioYearPlot(speedArr, userCamID)
    else:
        print("No cameras matching that ID were found in the database.")
    print("\n")
        
#input: array, either of speed camera or red light camera violations per year, integer userCamID 
#output: none
#purpose: helper function for numVioYearID that generates a plot of violations per year, outputs total violations per year
def vioYearPlot(array, userCamID):
    print("Yearly Violations for Camera " + userCamID)
    xAxis = []
    yAxis = []

    for row in array:
        xAxis.append(row[0])
        yAxis.append(row[1])
        print(f"{row[0]}" + " : " + f"{row[1]:,}")

    print("\n")

    yes = input("Plot? (y/n)")

    if(yes == "y"):
        plt.plot(xAxis, yAxis)
        plt.title("Yearly Violations for Camera " + userCamID)
        plt.xlabel("Year")
        plt.ylabel("Number of Violations")
        plt.show()

#input: sql variable dbCursor
#output: None
#purpose: Given year and camera id, finds total violations each month for that year for that camera
def vioMonthIDYear(dbCursor):
    userCamID = input("Enter a camera ID: \n")
    redSql = "SELECT SUM(RedViolations.Num_Violations) FROM RedCameras JOIN RedViolations ON RedCameras.Camera_ID = RedViolations.Camera_ID WHERE RedCameras.Camera_ID LIKE ?;"
    dbCursor.execute(redSql, (userCamID,))
    redArr = dbCursor.fetchone()
    if(redArr != None) and (redArr[0] != None):
        userYear = input("Enter a year: \n")
        redSql = "SELECT strftime('%m', RedViolations.Violation_date) as Month, strftime('%Y', RedViolations.Violation_date), SUM(RedViolations.Num_Violations) FROM RedCameras JOIN RedViolations ON RedCameras.Camera_ID = RedViolations.Camera_ID WHERE RedCameras.Camera_ID LIKE ? AND strftime('%Y', RedViolations.Violation_date) LIKE ? GROUP BY Month ORDER BY Month ASC;"
        dbCursor.execute(redSql, (userCamID, userYear,))
        redArr = dbCursor.fetchall()
        vioMonthPlot(redArr, userCamID, userYear)
    else:
        speedSql ="SELECT SUM(SpeedViolations.Num_Violations) FROM SpeedCameras JOIN SpeedViolations ON SpeedCameras.Camera_ID = SpeedViolations.Camera_ID WHERE SpeedCameras.Camera_ID LIKE ?;"
        dbCursor.execute(speedSql, (userCamID,))
        speedArr = dbCursor.fetchone()
        if(speedArr == None) or (speedArr[0] == None):
            print("No cameras matching that ID were found in the database.\n")
            return
        userYear = input("Enter a year: \n")
        speedSql ="SELECT strftime('%m', SpeedViolations.Violation_date) as Month, strftime('%Y', SpeedViolations.Violation_date), SUM(SpeedViolations.Num_Violations) FROM SpeedCameras JOIN SpeedViolations ON SpeedCameras.Camera_ID = SpeedViolations.Camera_ID WHERE SpeedCameras.Camera_ID LIKE ? AND strftime('%Y', SpeedViolations.Violation_date) LIKE ? GROUP BY Month ORDER BY Month ASC;"
        dbCursor.execute(speedSql, (userCamID, userYear,))
        speedArr = dbCursor.fetchall()
        vioMonthPlot(speedArr, userCamID, userYear)

        
#input: array, either of speed camera or red light camera violations per month per year based on camera ID, integer Camera ID, integer year 
#output: None
#purpose: helper function for vioMonthIDYear that generates a plot of violations per month for that year, for that camera, as well as outputing those numbers
def vioMonthPlot(array, userCamID, userYear):
    print("Monthly Violations for Camera " + userCamID + " in " + userYear)
    xAxis = []
    yAxis = []

    for row in array:
        xAxis.append(f"{row[0]}/{row[1]}")
        yAxis.append(row[2])
        print(f"{row[0]}/{row[1]} : {row[2]:,}")

    yes = input("Plot? (y/n) \n")

    if(yes == "y"):
        plt.plot(xAxis, yAxis)
        plt.title("Monthly Violations for Camera " + userCamID + " (" + userYear + ")")
        plt.xlabel("Month")
        plt.ylabel("Number of Violations")
        plt.show()

#input: sql variable dbCursor
#output: None
#purpose: Given a year, compares the amount of red light violations to speed violations
def compareVioYear(dbCursor):
    userYear = input("Enter a year: \n")
    redSql = "SELECT RedViolations.Violation_date, SUM(RedViolations.Num_Violations) FROM RedViolations WHERE RedViolations.Violation_date LIKE '%' || ? || '%' GROUP BY RedViolations.Violation_date ORDER BY RedViolations.Violation_date ASC;"
    dbCursor.execute(redSql, (userYear,))
    redArr = dbCursor.fetchall()
    redDisp = redArr[:5] + redArr[-5:]

    speedSql = "SELECT SpeedViolations.Violation_date, SUM(SpeedViolations.Num_Violations) FROM SpeedViolations WHERE SpeedViolations.Violation_date LIKE '%' || ? || '%' GROUP BY SpeedViolations.Violation_date ORDER BY SpeedViolations.Violation_date ASC;"
    dbCursor.execute(speedSql, (userYear,))
    speedArr = dbCursor.fetchall()
    speedDisp = speedArr[:5] + speedArr[-5:]

    print("Red Light Violations:")
    for row in redDisp:
        print(str(row[0]) + " " + str(row[1]))

    print("Speed Violations:")
    for row2 in speedDisp:
        print(str(row2[0]) + " " + str(row2[1]))

    userInput = input("\nPlot? (y/n) \n")
    if(userInput == "y"):
        year = int(userYear)
        start = datetime.date(year, 1, 1)
        end = datetime.date(year, 12, 31)
        day = datetime.timedelta(days = 1)
        xAxis = []
        i = start
        while i <= end:
            xAxis.append(i)
            i += day

        red = {datetime.date.fromisoformat(row[0]): row[1] for row in xAxis}
        speed = {datetime.date.fromisoformat(row2[0]): row2[1] for row2 in xAxis}
        red_counts = [red.get(d, 0) for d in xAxis]
        speed_counts = [speed.get(d, 0) for d in xAxis]
        plt.plot(xAxis, red_counts, color='red', label='Red Light')
        plt.plot(xAxis, speed_counts, color='Orange', label='Speed')
        plt.title("Violations Each Day of " + userYear)
        plt.xlabel("Day")
        plt.ylabel("Number of Violations")
        plt.legend()
        plt.show()
    print("\n")

#input: sql variable dbCursor
#output: None
#purpose: Printing the main menu including options
def findStreetCam(dbCursor):
    userStreet = input("Enter a street name: \n")
    redSql = "SELECT RedCameras.Camera_ID, RedCameras.Address, RedCameras.Longitude, RedCameras.Latitude FROM RedCameras WHERE RedCameras.Address LIKE '%' || ? || '%' ORDER BY RedCameras.Camera_ID ASC;"
    dbCursor.execute(redSql, (userStreet,))
    redArr = dbCursor.fetchall()

    speedSql = "SELECT SpeedCameras.Camera_ID, SpeedCameras.Address, SpeedCameras.Longitude, SpeedCameras.Latitude FROM SpeedCameras WHERE SpeedCameras.Address LIKE '%' || ? || '%' ORDER BY SpeedCameras.Camera_ID ASC;"
    dbCursor.execute(speedSql, (userStreet,))
    speedArr = dbCursor.fetchall()

    if((redArr == []) and (speedArr == [])):
        print("There are no cameras located on that street.")
        return
    
    print("List of Cameras Located on Street: " + userStreet)
    
    if(redArr != None):
        print("  Red Light Cameras:")
        for row in redArr:
            print(f"     {row[0]} : {row[1]} ({row[3]}, {row[2]})")
    
    if(speedArr != None):
        print("  Speed Cameras:")
        for row in speedArr:
            print(f"     {row[0]} : {row[1]} ({row[3]}, {row[2]})")

    userPlot = input("Plot? (y/n) \n")
    if(userPlot != "y"):
        return
    else:
        image = plt.imread("chicago.png")
        xydims = [-87.9277, -87.5569, 41.7012, 42.0868] # area covered by the map
        plt.imshow(image, extent=xydims)

        title = f"Cameras on Street: {userStreet}"
        plt.title(title)

        cityPlotHelper(redArr, "red")
        cityPlotHelper(speedArr, "orange")

        plt.xlim([-87.9277, -87.5569])
        plt.ylim([41.7012, 42.0868])
        plt.show()

def cityPlotHelper(array, col):
    x = []
    y = []
    cam_id = []

    for row in array:
        x.append(row[2])
        y.append(row[3])
        cam_id.append(row[0])

    plt.plot(x, y, color=col, marker='o')

    for row2 in array:
        a_camera_id = row2[0]
        xposition = row2[2]
        yposition = row2[3]
        plt.annotate(a_camera_id, (xposition, yposition))

if __name__ == "__main__":
    main()