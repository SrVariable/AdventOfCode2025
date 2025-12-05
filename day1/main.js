const fs = require("fs");

function customMod(n1, n2) {
    return (n1 % n2 + n2) % n2;
}

function partOne(filename) {
    const data = fs.readFileSync(filename, "utf8");
    const lines = data.split("\r\n");
    let count = 0;
    let dial = 50;
    lines.forEach((line) => {
        const direction = line[0];
        const num = Number(line.slice(1));

        if (direction === "L") {
            dial = customMod(dial - num, 100);
        } else if (direction === "R") {
            dial = customMod(dial + num, 100);
        }
        
        if (dial == 0) {
            count++;
        }
    })

    console.log(`Result is: ${count}`);
}

function partTwo(filename) {
    const data = fs.readFileSync(filename, "utf8");
    const lines = data.split("\r\n");
    let count = 0;
    let dial = 50;
    lines.forEach((line) => {
        const direction = line[0];
        num = Number(line.slice(1));

        while (num > 100) {
            count++;
            num -= 100;
        }

        if (direction === "L") {
            if (dial - num < 0 && dial != 0) {
                count++;
            }
            dial = customMod(dial - num, 100);
        } else if (direction === "R") {
            if (dial + num > 100 && dial != 0) {
                count++;
            }
            dial = customMod(dial + num, 100);
        }
        
        if (dial == 0) {
            count++;
        }
    })

    console.log(`Result is: ${count}`);
}


const filename = process.argv[2] ? process.argv[2] : "example_input.txt";
partOne(filename);
partTwo(filename);
