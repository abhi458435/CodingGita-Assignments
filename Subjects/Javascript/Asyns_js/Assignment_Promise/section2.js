//1.
// const p = new Promise((resolve, reject) => {
//   console.log("Inside executor");
//   resolve("Success");
// });
// console.log("After creating Promise");
// //Output:-
// // Inside executor
// // After creating Promise

//2.
// const order = new Promise((resolve, reject) => {
//   setTimeout(() => {
//     reject("Order failed");
//   }, 1000);
// });
// order.then((result)=>{
//     console.log(result)
// }).catch((err)=>{
//     console.log(err)
// })

//3.

//4.
// let promise=new Promise((kela,baigan)=>{
//     setTimeout(()=>{
//         kela("Python")

//     },1500)

// })
// promise.then((result)=>{
//     console.log(result)
// }).catch((err)=>{
//     console.log(err)
// })

//5.
// let promise=new Promise((res,rej)=>{
//     let isLoggedIn=true
//     if(isLoggedIn==true){
//         res("Welcome back!")
//     }else{
//         rej("Please Log in")
//     }

// })
// promise.then((result)=>{
//     console.log(result)
// }).catch((err)=>{
//     console.log(err)
// })