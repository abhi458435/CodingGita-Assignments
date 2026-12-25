//1.
// const p = Promise.resolve("Hello");
// p.then(msg => console.log(msg + "!")) //Hello!
//  .finally(() => console.log("Finished"));  //Finished

//2.
// const p = new Promise((resolve, reject) => {
//   reject("Something went wrong");
// });
// p.then((result)=>{
//     console.log(result)
// }).catch((err)=>{
//     console.log(err)
// })

//3.
//.then:-handle resolve function
//.catch:-handle reject function
//.finally:-runs always

//4.
// let promise=new Promise((res,rej)=>{
//     res("Data loaded")
// })
// promise.then((result)=>{
//     console.log(result)
// }).catch((err)=>{
//     console.log(err)
// }).finally(()=>{
//     console.log("Request completed")
// })

//5.
// let promise=new Promise((res,rej)=>{
//     rej("Network timeout")
// }).then((result)=>{
//     console.log(result)
// }).catch((err)=>{
//     console.log(err)
// }).finally(()=>{
//     console.log("Cleanup done")
// })

