from pyscript import document, display 

#This is the code used for the student profile output. 
def profile(e):
    letter1 = (document.getElementById("data1").value) #Gets the data straight from the "Name" box in HTML. 
    letter2 = (document.getElementById("data2").value) #Gets the data straight from the "Age" box in HTML.
    letter3 = (document.getElementById("data3").value) #Gets the data straight from the "School" box in HTML.
    letter4= 'Student Profile:'
    
    #I used \\ and \' as my two escape characters to make my last variable. 
    letter5 = """Click the refresh button\\
    click the X beside the url 
    of the website to exit 
    before you input a new student profile.
    It\'s to avoid duplication of information."""

    #This displays everything I need from my variables.
    display(letter4, "".join(letter1), "".join(letter2), "".join(letter3),  "".join(letter5),target="generation")





