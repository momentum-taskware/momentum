const taskModal = document.getElementById("taskModal");
const openTaskModal = document.getElementById("openTaskModal");
const closeTaskModal = document.getElementById("closeTaskModal");

//Open Task Form
openTaskModal.addEventListener("click", function() {
    taskModal.style.display = "block";
});

//Close Task Form
closeTaskModal.addEventListener("click", function() {
    taskModal.style.display = "none";
});

