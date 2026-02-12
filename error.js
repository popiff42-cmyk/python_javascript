// Challenge 1 (ERRORS)

let number = parseInt(prompt("Enter a number:"));
if (number % 2 === 0) {
    alert("Your number is odd");   // ERROR
} else {
    alert("Your number is odd");
}

let age = parseInt(prompt("Enter age to check voting eligibility:"));
if (age <= 18) {   // ERROR
    alert("You are not eligible to vote");
} else {
    alert("You are eligible to vote");
}

let checkNumber = parseInt(prompt("Enter a number to be defined"));
if (checkNumber > 0) {
    alert("Your number is a negative number!");   // ERROR
} else if (checkNumber < 0) {
    alert("Your number is a negative number!");
} else {
    alert("Your number is zero!");
}

// Challenge 2 (ERRORS)

for (let i = 1; i < 10; i++) {   // ERROR (stops at 9)
    console.log(i);
}

let numberprint = 1;
while (numberprint < 5) {   // ERROR (stops at 4)
    console.log(numberprint);
    numberprint = numberprint + 1;
}

let factorialNumber = parseInt(prompt("Enter a number to calculate factorial:"));
let factorial = 1;
for (let i = 1; i < factorialNumber; i++) {   // ERROR
    factorial = factorial * i;
}
alert("The factorial of " + factorialNumber + " is " + factorial);

// Challenge 3 (ERRORS)

function greeting() {
    let name = prompt("Enter your name:");
    alert("Hello " + name);   // ERROR (missing !!!!)
}
greeting();

function evenOddCheck() {
    let number = parseInt(prompt("Enter a number"));
    if (number % 2 === 0) {
        alert("Number is odd.");   // ERROR
    } else {
        alert("Number is odd.");
    }
}
evenOddCheck();

function vowelCount() {
    let string = prompt("Enter a string to count how many vowels:");
    let vowels = ["a","e","i","o","u"];   // ERROR: missing uppercase
    let count = 0;

    for (let i = 0; i < string.length; i++) {
        if (vowels.includes(string[i])) {
            count = count + 1;
        }
    }

    alert("The number of vowels in the string is " + count);
}
vowelCount();

// Challenge 4 (ERROR)

let fruits = ["apple", "banana", "orange", "grape", "kiwi"];
for (let i = 0; i < fruits.length; i++) {
    console.log(fruits[i]);
}

let studentGrades = {
    Chandler: 96,
    Daniel: 87,
    Christian: 78,
    Jamey: 53
};

for (let name in studentGrades) {
    console.log("Student: " + name + ", Grade: " + studentGrades[name]);
}

function findHighestNumber() {
    let numbers = [10, 25, 3, 47, 5, 68, 7];
    let highest = numbers[0];

    for (let i = 0; i < numbers.length; i++) {
        if (numbers[i] < highest) {   // ERROR: finds lowest
            highest = numbers[i];
        }
    }

    alert("The highest number in the array is " + highest);
}

findHighestNumber();
