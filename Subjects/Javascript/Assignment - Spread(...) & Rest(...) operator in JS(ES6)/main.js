//Spread with Arrays
//1.
// arr=[10,20,30]
// newArr=[...arr,40]
// console.log(arr)
// console.log(newArr)

//2.
// let frontend = ["HTML", "CSS"]
// let backend = ["Node", "MongoDB"]
// let fullStack=[...frontend,...backend]
// console.log(fullStack)

//3.
// let scores = [45, 67, 89, 32, 90]
// let newArr=[0,...scores,100]
// let text="JavaScript"
// let character=[...text]
// console.log(newArr)
// console.log(character)

//Spread with Objects
//1.let student = { name: "Arjun", age: 19 }
// let shallowCopy={...student}
// console.log(shallowCopy)

//2.
// let personal = { name: "Krishna", city: "Ahmedabad" }
// let academic = { branch: "CSE", year: 2 }
// let newObject={...personal,...academic}

//3.
// let user = { name:"Jenil", age: 20, city: "Surat" }
// let newUser={...user,age:21,college:"CodingGita"}
// console.log(user)
// console.log(newUser)

//Spread in Function Calls
//1.
// function multiply(a, b, c) {
//     return a * b * c;
// }

// let numbers = [2, 4, 5];

// console.log(multiply(...numbers));

//2.
// let numbers=[78,92,65,88,95]
// console.log(Math.max(...numbers))

//3.
// let arr=["Abhishek",18,"Kalol"]
// let arr2=["Abhishek",18,"Kalol","B.Tech"]
// let arr3=["Abhishek",18]
// function introduce(name,age,city){
//     console.log(`My Name is ${name} and i am ${age} years old and i live in ${city}`)
// }introduce(...arr)
// introduce(...arr2)
// introduce(...arr3)

// Rest in Function Parameters
// let numbers = [1, 2, 3, 4, 5];

// function sumAll(...numbers) {
//     let sum = 0;

//     for (let num of numbers) {
//         sum += num;
//     }

//     return sum;
// }

// console.log(sumAll(...numbers)); // 15
// console.log(sumAll(10, 20));     // 30
// console.log(sumAll(5, 6, 7));    // 18

//2.Create a function showDetails(firstName, ...otherInfo) that prints the first name separately and the remaining values as an array.


// function showDetails(firstName, ...otherInfo){
//    console.log(firstName)
//    console.log(otherInfo)
// }showDetails("Abhishek",18,"Kalol","B.Tech")

//3.
// marks=[36,39,38,32,37]
// function calculateAverage(...marks){
//     if(marks.length===0){
//         return 0
//     }
//     let sum=0
//     for(let num of marks){
//         sum+=num
//     }
//     let average=sum/marks.length
//     return average
    
// }
// console.log(calculateAverage(...marks))

//Rest in Array Destructuring
//1. let skills=["Html","CSS","JavaScript","React"]
// let [first,...rest]=arr
// console.log(first,rest)

//2.
// let colors=["Red", "Green", "Blue", "Yellow", "Purple"]
// let [first,second,...rest]=colors
// console.log(first)
// console.log(second)
// console.log(rest)

//3.
// let studentNames=["Arjun", "Mahir", "Krishna", "Jenil", "Aryan", "Dev"]
// let [moniter,viceMonitor,...students]=studentNames
// console.log(moniter)
// console.log(viceMonitor)
// console.log(students)

//Rest in Object Destructuring

//1.From this object:
// let student = { name: "Arjun", age: 19, branch: "CSE" }
// let {name,...details}=student
// console.log(name)
// console.log(details)

//2.
// let product = { id: 101, title: "Laptop", price: 45000, brand: "Dell", rating: 4.5 }
// let {title,price,...info}=product
// console.log(title,price)
// console.log(info)

//3.
// let user = { name: "Krishna", age: 20, city: "Ahmedabad", skills: ["HTML", "CSS", "JS"], college: "CodingGita" }
// let {name,skills,...profile}=user
// console.log(name)
// console.log(skills)
// console.log(profile)