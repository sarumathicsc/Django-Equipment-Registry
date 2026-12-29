//3 promises state
//resolve
const myPromise = new Promise((resolve, reject) => {
    resolve("Order delivered successfully!");
});
myPromise.then((message) => {
    console.log(message);
});
//reject
const myPromise2 = new Promise((resolve, reject) => {
    reject("Order cancelled!");
});
myPromise2.then((message) => {
        console.log(message);
    })
    .catch((error) => {
        console.log(error);
    });
//eg
const equipmentPromise = new Promise((resolve, reject) => {
    let available = true;

    if (available) {
        resolve("Laptop is available!");
    } else {
        reject("Laptop is not available!");
    }
});

equipmentPromise
    //handles success
    .then((message) => {
        console.log(message);
    })
    //handles failure
    .catch((error) => {
        console.log(error);
    });

//setTimeout
const deliveryPromise = new Promise((resolve, reject) => {
    setTimeout(() => {
        resolve("Equipment delivered!");
    }, 2000);
});
deliveryPromise.then((message) => {
    console.log(message);
});

//finally
const taskPromise = new Promise((resolve, reject) => {
    resolve("Task completed!");
});
taskPromise
    .then((message) => {
        console.log(message);
    })
    .catch((error) => {
        console.log(error);
    })
    .finally(() => {
        console.log("Task execution finished.");
    });

//promise chain -> multiple .then()
const orderPromise = new Promise((resolve) => {
    resolve(1000);
});

orderPromise
    .then((price) => {
        console.log("Original price:", price);
        return price - 100;
    })
    .then((discountedPrice) => {
        console.log("Discounted price:", discountedPrice);
        return discountedPrice + 50;
    })
    .then((finalPrice) => {
        console.log("Final price:", finalPrice);
    });

//asyn -> like fetching data from an API or waiting for a timer
async function greet() {
    return "Hello! Welcome to JavaScript.";
}
greet().then((message) => {
    console.log(message);
});

//await
function getMessage() {
    return new Promise((resolve) => {
        setTimeout(() => {
            resolve("Equipment data received!");
        }, 2000);
    });
}

async function displayMessage() {
    console.log("Fetching equipment...");

    const result = await getMessage();

    console.log(result);
    console.log("Process completed!");
}

displayMessage();

//try..catch
function getEquipment() {
    return new Promise((resolve, reject) => {
        reject("Equipment not found!");
    });
}

async function displayEquipment() {
    try {
        const result = await getEquipment();
        console.log(result);
    } catch (error) {
        console.log("Error:", error);
    }
}

displayEquipment();

//eg fetch equipment data
function getEquipment() {
    return new Promise((resolve) => {
        setTimeout(() => {
            resolve([
                { name: "Laptop", price: 50000 },
                { name: "Keyboard", price: 1500 },
                { name: "Monitor", price: 12000 }
            ]);
        }, 2000);
    });
}

async function displayEquipment() {
    try {
        console.log("Loading equipment...");

        const equipment = await getEquipment();

        equipment.forEach((item) => {
            console.log(item.name, "-", item.price);
        });

    } catch (error) {
        console.log("Error:", error);
    }
}

displayEquipment();

//using filter
async function displayEquipments() {
    try {
        console.log("Loading equipment...");

        const equipment = await getEquipment();

        const filteredEquipment = equipment.filter((item) => {
            return item.price > 10000;
        });

        filteredEquipment.forEach((item) => {
            console.log(item.name, "-", item.price);
        });

    } catch (error) {
        console.log("Error:", error);
    }
}

displayEquipments();
