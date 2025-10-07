// import React, { useState, useEffect } from "react";
//
// function TeacherAssignments() {
//   const [assignments, setAssignments] = useState([]);
//   const [newAssignment, setNewAssignment] = useState({
//     title: "",
//     description: "",
//     deadline: "",
//     class_group: "",
//   });
//   const [file, setFile] = useState(null);
//   const [classGroups, setClassGroups] = useState([]);
//   const [submissions, setSubmissions] = useState({});
//   const [loadingSubmissions, setLoadingSubmissions] = useState(null);
//
//   const token = localStorage.getItem("access");
//
//   // Fetch class groups
//   useEffect(() => {
//     fetch("http://127.0.0.1:8000/api/academics/classgroups/", {
//       headers: {
//         Authorization: `Bearer ${token}`,
//         "Content-Type": "application/json",
//       },
//     })
//       .then((res) => {
//         if (!res.ok) throw new Error(`Error ${res.status}`);
//         return res.json();
//       })
//       .then((data) => setClassGroups(data.results ? data.results : data))
//       .catch((err) => console.error("Error fetching classgroups:", err));
//   }, [token]);
//
//   // Fetch assignments
//   useEffect(() => {
//     fetch("http://127.0.0.1:8000/api/academics/assignments/", {
//       headers: {
//         Authorization: `Bearer ${token}`,
//         "Content-Type": "application/json",
//       },
//     })
//       .then((res) => {
//         if (!res.ok) throw new Error(`Error ${res.status}`);
//         return res.json();
//       })
//       .then((data) => setAssignments(data.results ? data.results : data))
//       .catch((err) => console.error("Error fetching assignments:", err));
//   }, [token]);
//
//   // Handle form input changes
//   const handleChange = (e) => {
//     setNewAssignment({ ...newAssignment, [e.target.name]: e.target.value });
//   };
//
//   // Handle file selection
//   const handleFileChange = (e) => {
//     setFile(e.target.files[0]);
//   };
//
//   // Submit new assignment
//   const handleSubmit = (e) => {
//     e.preventDefault();
//
//     const formData = new FormData();
//     formData.append("title", newAssignment.title);
//     formData.append("description", newAssignment.description);
//     formData.append("deadline", newAssignment.deadline);
//     formData.append("class_group", newAssignment.class_group);
//     if (file) formData.append("file", file);
//
//     fetch("http://127.0.0.1:8000/api/academics/assignments/", {
//       method: "POST",
//       headers: {
//         Authorization: `Bearer ${token}`,
//       },
//       body: formData,
//     })
//       .then((res) => {
//         if (!res.ok) throw new Error(`Error ${res.status}`);
//         return res.json();
//       })
//       .then((data) => {
//         alert("Assignment created successfully!");
//         setAssignments((prev) => [...prev, data]);
//         setNewAssignment({ title: "", description: "", deadline: "", class_group: "" });
//         setFile(null);
//       })
//       .catch((err) => {
//         console.error(err);
//         alert("Error creating assignment.");
//       });
//   };
//
//   // Fetch submissions for a given assignment
//   const handleViewSubmissions = (assignmentId) => {
//     setLoadingSubmissions(assignmentId);
//
//     fetch(`http://127.0.0.1:8000/api/academics/assignments/${assignmentId}/submissions/`, {
//     headers: {
//         Authorization: `Bearer ${token}`,
//             "Content-Type": "application/json",
//     },
// })
// .then((res) => {
//     if (!res.ok) throw new Error(`Error ${res.status}`);
//     return res.json();
// })
//     .then((data) => {
//         setSubmissions((prev) => ({
//             ...prev,
//             [assignmentId]: data.results ? data.results : data,
//         }));
//     })
//     .catch((err) => console.error("Error fetching submissions:", err))
//     .finally(() => setLoadingSubmissions(null));
// };
//
// return (
//     <div>
//         <h2>Teacher Assignments</h2>
//
//         {/* New assignment form */}
//         <form onSubmit={handleSubmit}>
//             <input
//                 type="text"
//                 name="title"
//                 placeholder="Title"
//                 value={newAssignment.title}
//                 onChange={handleChange}
//                 required
//             />
//             <input
//                 type="text"
//                 name="description"
//                 placeholder="Description"
//                 value={newAssignment.description}
//                 onChange={handleChange}
//                 required
//             />
//             <input
//                 type="datetime-local"
//                 name="deadline"
//                 value={newAssignment.deadline}
//                 onChange={handleChange}
//                 required
//             />
//
//             {/* ClassGroup dropdown */}
//             <select
//                 name="class_group"
//                 value={newAssignment.class_group}
//                 onChange={handleChange}
//                 required
//             >
//                 <option value="">-- Select Class Group --</option>
//                 {classGroups.map((cg) => (
//                     <option key={cg.id} value={cg.id}>
//                         {cg.department} - Year {cg.year}
//                     </option>
//                 ))}
//             </select>
//
//             {/* File upload */}
//             <input type="file" onChange={handleFileChange} />
//
//             <button type="submit">Create Assignment</button>
//         </form>
//
//         {/* Assignment list */}
//         <h3>Existing Assignments</h3>
//         {assignments.length === 0 ? (
//             <p>No assignments yet.</p>
//         ) : (
//             <ul>
//                 {assignments.map((a) => (
//                     <li key={a.id}>
//                         <strong>{a.title}</strong> — {a.description} (Due:{" "}
//                         {new Date(a.deadline).toLocaleString()})
//                         <button onClick={() => handleViewSubmissions(a.id)}>
//                             {loadingSubmissions === a.id ? "Loading..." : "View Submissions"}
//                         </button>
//
//                         {/* Submissions list */}
//                         {submissions[a.id] && (
//                             <ul>
//                                 {submissions[a.id].length === 0 ? (
//                                     <li>No submissions yet.</li>
//                                 ) : (
//                                     submissions[a.id].map((s) => (
//                                         <li key={s.id}>
//                                             <strong>{s.student_name}</strong> —{" "}
//                                             <a href={s.file} target="_blank" rel="noreferrer">
//                                                 View File
//                                             </a>{" "}
//                                             (Submitted: {new Date(s.submitted_at).toLocaleString()})
//                                         </li>
//                                     ))
//                                 )}
//                             </ul>
//                         )}
//                     </li>
//                 ))}
//             </ul>
//         )}
//     </div>
// );
// }
//
// export default TeacherAssignments;