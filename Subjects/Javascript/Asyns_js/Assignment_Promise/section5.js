//1.
// new Promise((resolve, reject) => {
//   throw new Error("Oops!");
// })
//   .then(result => console.log(result))
//   .catch(err => console.log("Caught:", err.message));

//2.
// Promise.resolve("Start")
//   .then(msg => {
//     throw new Error("Something failed");
//     console.log(msg);
//   })
//   .then(msg => console.log("This should not run"))
//   .catch(err => {
//     console.log(err.message);
//   });;
  
//3.

//4.
// Promise.resolve("Hello")
// .then(msg=>{
//     throw new Error("Something Went Wrong!")
// }).catch((err)=>{
//     console.log(err.message)
// })

//5.
// Promise.resolve("All good")
// .then(msg=>{
//     throw new Error("error 404")
// }).then((return)=>{

// })