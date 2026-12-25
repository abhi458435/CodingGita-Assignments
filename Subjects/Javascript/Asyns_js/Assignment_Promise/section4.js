//1.
// Promise.resolve(5)
//   .then(num => num * 2)
//   .then(num => num + 3)
//   .then(num => console.log(num));

//2.
// Promise.resolve(10)
//   .then(value => {
//    return value + 5;
//   })
//   .then(result => console.log(result));

//3.


//4.
// promise=Promise.resolve(4)
// promise.then((result)=>{
//     return result*2
// }).then(result=>result*2)
// .then(result=>console.log(result))

//5.
// promise=Promise.resolve("Step 1")
// promise.then((result)=>{
//     return result+"->"+"Step 2"
// }).then(result=>result+"->"+"Step 3")
// .then(result=>console.log(result))
