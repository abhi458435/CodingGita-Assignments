// What will be the state of the following Promise right after it is created?
//1
// const p = new Promise((resolve, reject) => {
//   setTimeout(() => resolve("Done"), 1000);
// });
// console.log(p); //pending

//2.Find and fix the issue in this code so that it correctly creates a Promise:
// const myPromise = new Promise((resolve, reject) => {
//   resolve("Hello");
// });
// console.log(myPromise)

//3.
//A .then
//B .catch
//C .finally

//4.
// let promise=new Promise((res,rej)=>{
//     setTimeout(()=>{
//       res("Learning Promises")
//     },2000)

// })
// promise.then((result)=>{
//     console.log(result)
// }).catch((err)=>{
//     console.log(err)
// })

//5.
// let promise=new Promise((res,rej)=>{
//     let status=Math.random()*100
//     if(status>50){
//         res("You Won!")
//     }else{
//         rej("Try Again")
//     }
// })
// promise.then((result)=>{
//     console.log(result)
// }).catch((err)=>{
//      console.log(err)
// })