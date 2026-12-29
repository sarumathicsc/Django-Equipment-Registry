//ARRAYS
//accessing element
const equipment = ["Laptop", "Printer", "Projector"];

console.log(equipment[0]);
console.log(equipment[2]);
console.log(equipment.length);

//ARRAY METHODS
let fruits = ["Apple", "Banana"];

fruits.push("Mango");
console.log(fruits);

fruits.pop();
console.log(fruits);

fruits.unshift("Orange");
console.log(fruits);

fruits.shift();
console.log(fruits);

//3 IMPORTANT FUNCTIONS
const equipments = ["Laptop", "Printer", "Projector", "Laptop"];
// Convert names to uppercase
const upperNames = equipments.map(item => item.toUpperCase());
console.log(upperNames);
// Select only Laptop
const laptops = equipments.filter(item => item === "Laptop");
console.log(laptops);
// Print each equipment name
equipments.forEach(item => {
    console.log("Equipments: " + item);
});
//prints only first matched element
const Equipment = [
    { name: "Laptop", price: 50000 },
    { name: "Printer", price: 15000 },
    { name: "Projector", price: 40000 }
];
const result = Equipment.find(item => item.name === "Printer");
console.log(result);
console.log(result.price);

//OBJECTS
const student = {
    name: "Saru",
    department: "AI & DS",
    year: 3,
};
console.log(student.name);
console.log(student.department);
console.log(student.year);

// Add a new property
student.college = "Dr. N.G.P. Institute of Technology";

// Update year
student.year = 4;

// Delete department
delete student.department;

// Print final object
console.log(student);

//arrays of object
const students = [
    { name: "Arun", department: "CSE", mark: 85 },
    { name: "Priya", department: "AI&DS", mark: 92 },
    { name: "Kavin", department: "ECE", mark: 78 }
];

// Display all student names
students.forEach(student => {
    console.log(student.name);
});

// Find students who scored above 80
const toppers = students.filter(student => student.mark > 80);

console.log(toppers);

//OBJECT DESTRUCTION
const Equipments = {
    name: "Laptop",
    type: "Electronics",
    price: 50000,
    code: "EQ101"
};

const { name, price, code } = Equipments;

console.log("Equipment:", name);
console.log("Price:", price);
console.log("Code:", code);

//ARRAY DESTRUCTION
const [first, second, third] = equipment;

console.log("First:", first);
console.log("Second:", second);
console.log("Third:", third);

//JSON
//object -> string
const jsonData = JSON.stringify(student);

console.log(jsonData);
console.log(typeof jsonData);

//string -> object
const jsondata = '{"name":"Printer","type":"Office","price":15000}';

// Convert JSON string into JavaScript object
const equip = JSON.parse(jsondata);

// Access object properties
console.log("Name:", equip.name);
console.log("Type:", equip.type);
console.log("Price:", equip.price);
console.log(typeof equip);

//JSON with Arrays of Objects
const equipment1 = [
    { name: "Laptop", type: "Electronics", price: 50000 },
    { name: "Printer", type: "Office", price: 15000 },
    { name: "Projector", type: "Electronics", price: 40000 }
];

// Convert array into JSON
const jsonData1 = JSON.stringify(equipment1);

console.log("JSON Data:");
console.log(jsonData1);

// Convert JSON back into an array
const receivedData = JSON.parse(jsonData1);
console.log("\nReceived Equipment:");

receivedData.forEach(item => {
    console.log("Name:", item.name);
    console.log("Price:", item.price);
});

//json eg
const jsonData2 = `[
    {"name": "Laptop", "price": 50000},
    {"name": "Printer", "price": 15000},
    {"name": "Projector", "price": 40000}
]`;

// Step 1: Convert JSON into JavaScript array
const equipment2 = JSON.parse(jsonData2);

// Step 2: Display all equipment names
console.log("Equipment List:");

equipment2.forEach(item => {
    console.log(item.name);
});

// Step 3: Filter equipment above 20000
const costly = equipment2.filter(item => item.price > 20000);

console.log("\nCostly Equipment:");
console.log(costly);

// Step 4: Count equipment
console.log("\nTotal Equipment:", equipment2.length);

//API FETCHING
fetch("https://jsonplaceholder.typicode.com/users")
    .then(response => response.json())
    .then(data => {
        console.log(data);
    });

//using forEach
fetch("https://jsonplaceholder.typicode.com/users")
    .then(response => response.json())
    .then(data => {
        data.forEach(user => {
            console.log(user.name);
        });
    });

//using filter
fetch("https://jsonplaceholder.typicode.com/users")
    .then(response => response.json())
    .then(data => {
        const result = data.filter(user => {
            return user.address.city === "Gwenborough";
        });

        console.log(result);
    });

//using .catch()
fetch("https://jsonplaceholder.typicode.com/invalid-url")
    .then(response => {
        if (!response.ok) {
            throw new Error("API request failed!");
        }

        return response.json();
    })
    .then(data => {
        console.log(data);
    })
    .catch(error => {
        console.log("Error:", error.message);
    });

//asyn func
async function getUsers() {

    const response = await fetch(
        "https://jsonplaceholder.typicode.com/users"
    );

    console.log(response.status);

}

getUsers();

//await
async function getUsers() {
    const response = await fetch(
        "https://jsonplaceholder.typicode.com/users"  );
    const data = await response.json()
    console.log(data);
}
getUsers();

//try...catch
async function getUsers() {

    try {
        const response = await fetch(
            "https://jsonplaceholder.typicode.com/invalid-url"
        );

        if (!response.ok) {
            throw new Error("API request failed!");
        }

        const data = await response.json();

        console.log(data);

    } catch (error) {
        console.log("Error:", error.message);
    }
}

getUsers();

//for each
async function getUsers() {

    try {
        const response = await fetch(
            "https://jsonplaceholder.typicode.com/users"
        );

        if (!response.ok) {
            throw new Error("API request failed!");
        }

        const data = await response.json();

        data.forEach(user => {
            console.log(user.name);
        });

    } catch (error) {
        console.log("Error:", error.message);
    }
}

getUsers();

//POST Method
async function createPost() {

    const response = await fetch(
        "https://jsonplaceholder.typicode.com/posts",
        {
            //Sends data to the server
            method: "POST",
            //Specifies the type of data being sent
            headers: {
                //Tells the server that the data is JSON
                "Content-Type": "application/json"
            },
            //Converts JavaScript object into JSON text,Contains the data being sent
            body: JSON.stringify({
                title: "My First Post",
                body: "Learning Fetch API",
                userId: 1
            })
        }
    );
    //Converts the server response into JavaScript data
    const data = await response.json();

    console.log(data);
}

createPost();