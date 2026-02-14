let users = [];
let editIndex = -1;

const input = document.getElementById("username");
const addBtn = document.getElementById("addBtn");
const table = document.getElementById("userTable");

addBtn.addEventListener("click", function () {
    const name = input.value.trim();
    if (editIndex === -1) {
        users.push(name);   
    } else {
        users[editIndex] = name;  
        editIndex = -1;
        addBtn.innerText = "Add User";
    }
    input.value = "";
    displayUsers();
});

function displayUsers() {
    table.innerHTML = "";
    users.forEach((user, index) => {
        table.innerHTML += `
            <tr>
                <td>${index + 1}</td>  
                <td>${user}</td>       
                <td>
                    <button onclick="editUser(${index})">Edit</button>
                    <button onclick="deleteUser(${index})">Delete</button>
                </td>
            </tr>
        `;
    });
}

function editUser(index) {
    input.value = users[index];
    editIndex = index;
    addBtn.innerText = "Update User";
}

function deleteUser(index) {
    users.splice(index, 1);
    displayUsers();
}
