//1
// class Laptop {
//     constructor(brand, ram) {
//         this.brand = brand;
//         this.ram = ram;
//     }
//     showSpecs() {
//         console.log(`Brand: ${this.brand}, RAM: ${this.ram}GB`);
//     }
// }
// const l1 = new Laptop("HP", 16);
// l1.showSpecs();

//2
// class Temperature {
//     constructor(celsius) {
//         this.celsius = celsius;
//     }
//     toFahrenheit() {
//         return (this.celsius * 9/5) + 32;
//     }
// }
// const t = new Temperature(25);
// console.log(t.toFahrenheit());

//3.
// What is the difference between a class declaration and creating objects from it? Explain the role of the constructor and why methods defined inside a class are shared among all instances

//Ans:-
// A class is a blueprint for creating multiple objects & instance but when your create single object in key-value pair.
//main role of constructor properties is Initialize object properties

//4.
// class MovieTicket{
//     constructor(movieName,seatNumber,price){
//         this.movieName=movieName
//         this.seatNumber=seatNumber
//         this.price=price

//     }
//     printTicket(){
//         console.log(`Movie Name:${this.movieName}
// Seat Number: ${this.seatNumber}
// Price:   ${this.price}`)
//     }
// }
// let t1=new MovieTicket("EETHA",11,399)
// t1.printTicket()
// console.log("....................")
// let t2=new MovieTicket("BahuBali",15,799)
// t2.printTicket()
// console.log("....................")
// let t3=new MovieTicket("Avenger",23,859)
// t3.printTicket()

//5.
// class WaterBottle{
//     constructor(brand,capacityInLitres){
//         this.brand=brand
//         this.capacityInLitres=capacityInLitres

//     }
//     isReusable(){
//         if(this.capacityInLitres>1){
//             console.log("True")
//         }
//         else{
//             console.log("False")
//         }
//     }
// }
// let w1=new WaterBottle("Bisleri",1)
// w1.isReusable()


//2. What is Inheritance?


// Q1. Debug the code & Guess the output
// class Appliance {
//     constructor(name) {
//         this.name = name;
//     }
//     turnOn() {
//         console.log(`${this.name} is now ON`);
//     }
// }
// class Fan extends Appliance {
//     rotate() {
//         console.log(`${this.name} is rotating`);
//     }
// }
// const f = new Fan("Fan");
// f.turnOn();
// f.rotate();

//2.
// class Instrument {
//     constructor(type) {
//         this.type = type;
//     }
// }
// class Guitar extends Instrument {
   
//     play() {
//         console.log(`Playing the ${this.type}`);
//     }
// }
// const g = new Guitar("Acoustic");
// g.play();
// console.log(g.type);

//3.to access parent property,extends keyword parent 

//4.
// class Furniture{
//     materialInfo(){
//         console.log("Made of wood")

//     }

// }
// class Chair extends Furniture{
//     hasArmrest(){

//     }


// }
// let a=new Chair()
// a.materialInfo()
// a.hasArmrest()

//5
// class Account{
//     constructor(username,email){
//         this.username=username
//         this.email=email

//     }

// }
// class PremiumAccount extends Account{
//     constructor(username,email,subscriptionPlan){
//        super(username,email)
//         this.subscriptionPlan=subscriptionPlan

//     }


// }

// let a1=new PremiumAccount("Abhishek","ak8827102@gmail.com","Gold")
// console.log(a1)

// 3. What is super() in JavaScript?
//1. class Device {
//     constructor(brand) {
//         this.brand = brand;
//     }
// }
// class Smartphone extends Device {
//     constructor(brand, os) {
//         this.os = os;
//         this.brand = brand;
//     }
//     info() {
//         console.log(`${this.brand} runs on ${this.os}`);
//     }
// }
// const s = new Smartphone("OnePlus", "Android");
// s.info();

// Q2. Debug the code & Guess the output
// class Food {
//     constructor(name) {
//         this.name = name;
//     }
// }
// class Pizza extends Food {
//     constructor(name, size) {
//         super(name);
//         // this.name=name?
//         this.size = size;
//     }
//     order() {
//         console.log(`Ordered ${this.size} ${this.name}`);
//     }
// }
// const p = new Pizza("Margherita", "Large");
// p.order();

//3.
// Why must super() be called before using this inside a child class constructor? What error occurs if super() is omitted when the child class defines its own constructor?
// bcoz super calls the parent constructor
//4.
// class Course{
//     constructor(title,duration){
//         this.title=title
//         this.duration=duration
//     }

// }
// class OnlineCourse extends Course{
//     constructor(title,duration,platform){
//         super(title,duration)
//         this.platform=platform

//     }
//     showCourseInfo(){
//         console.log(`Title:${this.title}
// Duration:${this.duration}
// Platform:${this.platform}`)
//     }
// }
// let a=new OnlineCourse("Jee Mains & Advanced",2,"online")
// a.showCourseInfo()

//5.
// class VehiclePart{
//     constructor(partName,cost){
//         this.partName=partName
//         this.cost=cost

//     }
// }
// class Engine extends VehiclePart{
//     constructor(partName,cost,horsePower){
//         super(partName,cost)
//         this.horsePower=horsePower

//     }
//     details(){
//         console.log(`Part Namme:${this.partName}
// Cost:${this.cost}   
// Horse Power:${this.horsePower} `)
//     }
// }
// let e1=new Engine("Tyre",5000,"80kw")
// e1.details()


// 4. Method Overriding
//1.
// class MediaPlayer {
//     play() {
//         console.log("Playing media...");
//     }
// }
// class VideoPlayer extends MediaPlayer {
//     play() {
//         console.log("Playing video with subtitles");
//     }
// }
// const v = new VideoPlayer();
// v.play();

//2.
// class NotificationService {
//     send() {
//         console.log("Sending notification");
//     }
// }
// class PushNotification extends NotificationService {
//     send() {
//         // super.send;
//         console.log("Push notification delivered");
//     }
// }
// const n = new PushNotification();
// n.send();

//3.

//4.
// class Transport{
//     move(){
//         console.log("Transport is Moving...")
//     }
// }
// class Train extends Transport{
//     move(){
//         console.log("Train is Moving Towards Bihar")
//     }
// }
// class Airplane extends Transport{
//     move(){
//         console.log("Airplane is Moving Towards Patna Airport")
//     }
// }
// let t=new Train()
// t.move()
// let a=new Airplane()
// a.move()

//5.
// class Report{
//     generate(){
//         console.log("File Generated.")
//     }
// }
// class PDFReport extends Report{
//     generate(){
//         //  super.generate()
//         console.log("Pdf Generated.")
//     }
// }
// class ExcelReport extends Report{
//     generate(){
//         // super.generate()
//         console.log("Excel Report Generated.")
//     }
// }
// let p=new PDFReport()
// p.generate()

// let e=new ExcelReport()
// e.generate()

// 5. Types of Inheritance in JavaScript
//1.
// class X {
//     showX() { console.log("X"); }
// }
// class Y extends X {
//     showY() { console.log("Y"); }
// }
// class Z extends Y{
//     showZ() { console.log("Z"); }
// }
// const obj = new Z();
// obj.showX();

//2.
// class Machine {
//     power() { console.log("Power ON"); }
// }
// class Computer extends Machine {
//     boot() { console.log("Booting OS"); }
// }
// class Laptop extends Computer {
//     fold() { console.log("Laptop folded"); }
// }
// const l = new Laptop();
// l.power();
// l.boot();
// l.fold();

//3

//4.
// class Gadget{
//     details(){
//         console.log("Gadget is Prohibited..")
//     }
// }
// class Phone extends Gadget{
//      phoneCondition(){
//         console.log("Phone is not Working Properly")
//     }
// }
// class Smartphone extends Phone{
//      price(){
//         console.log("Smartphone is too expensive")
//     }
// }

// let s1=new Smartphone()
// s1.details()
// s1.phoneCondition()
// s1.price()


//5.
// class Document{
//     open(){
//         console.log("Document is opening..")
//     }

// }

// class PDF extends Document{
//     displayPdf(){
//         console.log("Document is not in pdf form")
//     }
// }
// class Word extends PDF{
//     word(){
//         console.log("Word is Best Platform for Open Document")
//     }
// }
// let a=new Word()
// a.open()
// a.displayPdf()
// a.word()


// 6. Class vs Object
// Q1. Debug the code & Guess the output

// class Camera {
//     constructor(megapixels) {
//         this.megaPixels = megapixels;
//     }
// }
// const c1 =new  Camera(48);
// console.log(c1)
// console.log(c1["megaPixels"])

// Q2. Debug the code & Guess the output
//Doubt

// class Pen {
//     constructor(color) {
//         this.color = color;
//     }
// }
// const p1 = new Pen("Blue");
// const p2 = [...p1];
// p2.color = "Black";
// console.log(p1.color);
// console.log(p2.color);

//3.

//4.
// class Watch{
//     constructor(brand,type){
//         this.brand=brand
//         this.type=type
//     }
//     showDetails(){
//         console.log(`Brand:${this.brand}
// Type:${this.type}`)
//     }
// }
// let w1=new Watch("Titan","Analog")
// let w2=new Watch("Casio","Digital")
// let w3=new Watch("Fastrack","Analog")
// w1.showDetails()
// console.log("................")
// w2.showDetails()
// console.log("................")
// w3.showDetails()

//5.
// class Scoreboard{
//     constructor(score){
//         this.score=score
//     }
//     addPoints(points){

//     }
//     getScore(){

//     }

    
// }