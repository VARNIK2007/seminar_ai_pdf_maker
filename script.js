document.getElementById("reportForm").addEventListener("submit", function (event) {
  event.preventDefault();

  const reportData = {
    studentName: document.getElementById("studentName").value,
    rollNumber: document.getElementById("rollNumber").value,
    branch: document.getElementById("branch").value,
    semester: document.getElementById("semester").value,

    topic: document.getElementById("topic").value,
    academicYear: document.getElementById("academicYear").value,

    supervisorName: document.getElementById("supervisorName").value,
    supervisorDesignation: document.getElementById("supervisorDesignation").value,

    coordinatorName: document.getElementById("coordinatorName").value,
    coordinatorDesignation: document.getElementById("coordinatorDesignation").value,

    hodName: document.getElementById("hodName").value,
    hodDesignation: document.getElementById("hodDesignation").value,
  };

  console.log("Report Data:");
  console.log(reportData);

  const successMsg = document.getElementById("successMessage");
  successMsg.style.display = "block";
  successMsg.scrollIntoView({ behavior: "smooth", block: "center" });
});
