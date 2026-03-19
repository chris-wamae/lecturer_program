# Lecturer Functionalities
# •	View Assigned Modules: View the list of modules assigned to the lecturers.
# •	Record Grades: Add or update student grades for a specific module.
# •	View Student List: Display the list of students enrolled in each assigned module.
# •	Track Attendance: Mark attendance for students.
# •	View Student Grades: Access grades for students in each of the lecturer's modules.	

# we read information from text file
with open('data.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# create list with data from text file
listOfStudents = eval(lines[0].strip())

listOfCourses = eval(lines[1].strip())

listOfLectures = eval(lines[2].strip())

admin = eval(lines[3].strip())

listOfRegistrars = eval(lines[4].strip())

listOfAccountant = eval(lines[5].strip())
# print(listOfStudents)
# print(listOfCourses)
# print(listOfLectures)
# print(admin)
# print(listOfRegistrars)
# print(listOfAccountant)

def updateListInTextFile():
    #we update text file info
    with open('data.txt', 'w', encoding='utf-8') as f:
        f.write(str(listOfStudents) + '\n')
        f.write(str(listOfCourses) + '\n')
        f.write(str(listOfLectures) + '\n')
        f.write(str(admin) + '\n')
        f.write(str(listOfRegistrars) + '\n')
        f.write(str(listOfAccountant) + '\n')



#loop through the list of lecturers
#for each item(list), use the first(name) and last items(module) to print a statement
#that shows who the lecturer in charge of each module is
def viewAssignedModules():
    for singleLec in listOfLectures:
        print(singleLec[0],"is in charge of",singleLec[2])


#loop through the list of courses
#for each list in it check if the first array item matches the module
#if it does store the next array item as moduleStudentGrades which is a list of lists
#loop through moduleStudentGrades and check if the first array item matches the studentID
#if it does change the third array item to be the grade provided
 
def changeStudentModuleRecord(module,studentID,grade=None,attendance=None):
    moduleStudentGrades = []
    for course in listOfCourses:
        if course[0] == module:
            moduleStudentGrades = course[1]
            for studentGrade in moduleStudentGrades:
                if studentGrade[0] == studentID:
                    if(grade != None):
                        studentGrade[1] = grade
                    else:
                        studentGrade[2] = attendance
            updateListInTextFile()

#change attendance
#changeStudentModuleRecord('Math','001',None,'67%')

#change grade
#changeStudentModuleRecord('Math','001',69,None)

#loop through the list of courses and check which matches the module
#loop through the second item of the found one and store all the first 
#items in enrolledStudentID's
#create enrolledStudentsNames list
#loop through the list of Students checking if the ID's in the first pos
#match the enrolledStudentID's
#if they do add the second list item to enrolledStudentNames
#loop through the enrolledStudentNames list and print each name on a new line
def showEnrolledStudentsForModule(module): 
    #print(listOfStudents)
    enrolledStudentIDs = []
    enrolledStudentNames = []
    for course in listOfCourses:
        if course[0] == module:
            for enrolledStudent in  course[1]:
                    enrolledStudentIDs.append(enrolledStudent[0])
            for studentID in enrolledStudentIDs:
                for student in listOfStudents:
                    if studentID == student[0]:
                        studentDetails = ("Name: %s | Student ID: %s" % (student[1],student[0]))
                        enrolledStudentNames.append(studentDetails) 
    for studentName in enrolledStudentNames:
        print(studentName)

#showEnrolledStudentsForModule('Math')

#loop through the list of lecturers
#in each iteration check the first list item (lecName)
#if it matches the lecturerName arg save the third list
#item as moduleName
#create a studentIDandGrade empty list
#loop through the list of courses
#each iteration returns a list
#check whether the first item matches moduleName
#if it does, loop through the second array item which return a list on each iteration
#push the first two items on each iteration to a new list and then push that list 
#to the studentIDandGrade list 
#create a studentNameAndGrade list
#loop through the list of students
#on each iteration check if the first array item matches the first array item in the studentIDandGrade list
#if it does, create a statement (string) using the second list item in the first array(studentName) and the 
#second list item in the second array that shows the grade belows to the student and add
#it to the studentNameAndGrade list
#loop through the studentNameAndGrade list and print the next item on each iteration
def viewStudentGrades(lecturerName):
    moduleName = ""
    studentIDsandGrades = []
    studentGradesAndNames = []
    copyOfListOfStudents = listOfStudents
    for lecturer in listOfLectures:
        if lecturer[0] == lecturerName:
            moduleName = lecturer[2]
            for course in listOfCourses:
                if course[0] == moduleName:
                    for enrolledStudents in course[1]:
                        studentIDsandGrades.append([enrolledStudents[0],enrolledStudents[1],enrolledStudents[2]])
        for student in copyOfListOfStudents:
            for studentGradeAndID in studentIDsandGrades:
                if student[0] == studentGradeAndID[0]:
                    newStudentGradeAndName = "%s has a score of %s and an attendance record of %s" % (student[1],studentGradeAndID[1],studentGradeAndID[2]) 
                    studentGradesAndNames.append(newStudentGradeAndName)
                    studentGradeAndID[0] = None
    for studentGradeAndName in studentGradesAndNames:
        print(studentGradeAndName)

#viewStudentGrades("Yousuf Unid")                  

#loop through the list of lecturers
#check if the first item matches the lecName
#if none do print lec no exist and prompt user from start again
#if it does check whether the second item matches the lecPassword
#if no match print invalid password and prompt user from start again
#if both match, store the third item as module

#print welcome message 
#present list for lec to choose desired functionality by inputing an int for each option
#if input is out of bounds repeat prompt
#else 
    #if input is 1.View assigned modules 
        #call the app. method
        #provide option to go back to prev. menu after
    #if input is 2.Change a students grade
        #show all students in course using app. method
        #ask for studentID and store if valid else repeat prompt
        #ask for grade and store if valid else repeat prompt 
        #call changeStudentModuleRecord with module, studentID and grade 
        #with attendance set to none
        #show the new data by calling view studentGrades with the lec name 
        #provide option to go back to prev. menu after
    #if input is 3.Change students attendance
        #repeat the above but ask for attendance instead and set grade to None on call
        #provide option to go back to prev. menu after
    #if input is 4. Show students in module
        #call app. method
        #provide option to go back to prev. menu after
    #if input is 5. view student grades
        #call app. method
        #provide option to go back to prev. menu after

print("Welcome to the lecturer login")
print("")

def getLecObject():
    count = 0
    while True:
        if count == 0:    
                name = input("Please enter your full name: ")
        else:
                print("A lecturer with that name does not exist, please try again")
                print("")
                name = input("Please enter your full name: ")
        for lc in listOfLectures:
            if lc[0] == name:
                return lc
        count += 1

lecObject = getLecObject()

def authenticateLec():
    count = 0
    while True:
        if count == 0:
            print("")
            passWord = input("Please enter your password to complete the login: ")
            print("")
        else:
            print("Invalid password, please try again")
            passWord = input("Please enter your password to complete login: ")
        for lec in listOfLectures:
            if lec[1] == passWord:
                print("You have successfully been logged in ")
                print("")
                return

authenticateLec()

#validates that the grade data type entered is appropriate and that it is within a valid range
def gradeValidator(grade):
    #grade must be a float/int between 0 and 100
    try:
        grade = int(grade)
        if(grade < 0):
            print("")
            print("The grade cannot be less than 0")
            print("")
            return False
        if(grade > 100):
            print("")
            print("The grade cannot be greator than 100")
            print("")
            return False
        return True
    except:
        print("")
        print("Invalid grade, the grade must be a whole number")
        print("")
        return False
    

#validates that the attendance data type entered is appropriate and that it is within a valid range
def attendanceValidator(attendance):
    try:
        attendance = int(attendance)
        if(attendance < 0):
            print("")
            print("The attendance cannot be less than 0")
            print("")
            return False
        if(attendance > 100):
            print("")
            print("The attednace cannot be greator than 100")
            print("")
            return False
        return True
    except:
        print("")
        print("Invalid attendance value, the attendance must be a whole number")
        print("")
        return False


def functionalityInUI(userChoiceInt):
    if userChoiceInt == 1:
        print("")
        print("Here are the lecturers and the modules they are assigned to:")
        print("")
        viewAssignedModules()
    elif userChoiceInt == 2:
        print("")
        print("Here are the students currently enrolled in your module: ")
        print("")
        showEnrolledStudentsForModule(lecObject[2])
        while True:
            count = 0
            updatedGrade = False
            if count == 0:
                count+=1
                print("")
                stdID = input("Please enter a student's ID from the list to continue: ")
                print("")
                for stud in listOfStudents:
                    if stud[0] == stdID:
                        newGrade = input("Please enter the new student grade: ")
                        print("")
                        while gradeValidator(newGrade) == False:
                            newGrade = input("Please enter the new student grade: ")
                            print("")
                        changeStudentModuleRecord(lecObject[2],stdID,newGrade,None)
                        print("Here are the updated records: ")
                        print("")
                        viewStudentGrades(lecObject[0])
                        updatedGrade = True
                        break
            if updatedGrade == True:
                break
    elif userChoiceInt == 3:
        print("")
        print("Here are the students currently enrolled in your module: ")
        print("")
        showEnrolledStudentsForModule(lecObject[2])
    elif userChoiceInt == 4:
        print("")
        print("Here are the students currently enrolled in your module: ")
        print("")
        showEnrolledStudentsForModule(lecObject[2])
        while True:
            count = 0
            updatedGrade = False
            if count == 0:
                count+=1
                stdID = input("Please enter a student's ID from the list to continue: ")
                print("")
                for stud in listOfStudents:
                    if stud[0] == stdID:
                        newAttendance = input("Please enter the new student attendance: ")
                        newAttendance = newAttendance.replace("%","")
                        while attendanceValidator(newAttendance) == False:
                             newAttendance = input("Please enter the new student attendance: ")
                             newAttendance = newAttendance.replace("%","")
                        newAttendance = newAttendance + "%"
                        changeStudentModuleRecord(lecObject[2],stdID,None,newAttendance)
                        print("")
                        print("Here are the updated records: ")
                        print("")
                        viewStudentGrades(lecObject[0])
                        updatedGrade = True
                        break
            if updatedGrade == True:
                break
    elif userChoiceInt == 5:
        print("")
        viewStudentGrades(lecObject[0])
    

def lecMenu():
    while True:
        print("")
        print("Here are the available functionalities...")
        print("")
        print("1. View assigned modules")
        print("2. Add or update the grade of a student in your module")
        print("3. View the students currently enrolled in your module")
        print("4. Add or update the attendance of a student in your module")
        print("5. View the perfomance of the students in your module")
        print("6. Exit the application")
        print("")
        choice = input("Select a number from the list and press enter to continue ")
        try:
            choice = int(choice)
            if(choice < 1 or choice > 6):
                print("Inavalid choice, please try again")
                print("")
            elif choice != 6:
                functionalityInUI(choice)
            else:
                return None
                # print("")
                # inp = input("Press Enter/Return to show the menu || Press X then Enter/Return to exit the application: ")
                # print("")
                # if(inp == "x" or inp == "X"):
                #     return None
        except:
            print("Inavalid choice, please try again")
            print("")


lecMenu()




 
