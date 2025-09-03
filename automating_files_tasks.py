#FUNCTION COUNT_WORDS
    #Step One
    #create function  with a parameter so that we can pass in the name of a file to work with
    #Step 2
    #Wrtie code to open the file and read in the data as a variable
   #step 3: take the variable with the data and convert it into a list of words.
    #step 4: we are going to find out the lenght of the list to determine the number of words in file.
    #Step 5 Print the result out to the user using an f string.
#END


import os


#This imports the os module which allows interaction with the operating system on your machine
#e.g. changing directories,handling file paths.

def count_words(filename):
        #anything that is indetned is code belonging to the function

    """Count the approx number of words in a file"""
    #opening up the file in read mode i..e the defualt
    with open(filename, endcoding='utf-8') as f:
        #create a variable that will be used to store in the data from the file.
        content= f.read()
        #split takes strings stored in to a variable splits it up in to invdiiual words and stores in to a list.
        words= content.split()


        #Using the len function and passing in the variable called words which has the list
        #to determine the number of words..
        num_words=len(words)

        #print the result to the user using text and the variable has the result
        print(f'The file {filename} has {num_words} words')


def main():
    #create a list of the names of the files that I want to work with in my directory.
    file_names= ['alice.txt','little_women.txt','moby_dick.txt']

    os.chdir('C:\\Users\\JAMESDONOGHUE-STUDEN\\OneDrive - Atlantic TU\\ADVANCED PROGRAMMING\\week 10\python\\literay')
    #acessing the directory and showing os where to go to acess the files. this function is taken from the imported os.
    #chdir stands changing directory and ensures that before we try to open files, we are pointing to the correct
    #directory where the files are.
    #esnure to use \\ to represent a backslash as part of the file path. Known as an escape sequence
    #need to double up on the back slash \. python normally thinks that the \ is coming after a special character.

    #creating a loop which will loop over the list above
    #then call the customised function to get it to run and pass in the name of the file to get in to run.
    #using an enhanced for loop. can be used when you have a list with diffrent items in it.
    for filename in file_names:
        #call the customised function and pass in name of file want to open
        count_words(filename)

#call to the main function to get it to run
#Remember iniside the main function we call the customised function 3 times
#because our list with the filenames has three values in it
main()
