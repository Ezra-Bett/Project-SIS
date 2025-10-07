import React, { useState, useEffect } from "react";
import axios from "axios";
import BaseNavbar from "../components/BaseNavbar";
import "bootstrap/dist/css/bootstrap.min.css";

function Assignments() {
    const [assignments, setAssignments] = useState([]);
    const [submissions, setSubmissions] = useState({});
    const [files, setFiles] = useState({});

    useEffect(() => {
        const token = localStorage.getItem("access");


// Fetch assignments
axios
  .get("http://localhost:8000/api/academics/assignments/", {
    headers: { Authorization: `Bearer ${token}` },
  })
  .then((res) => setAssignments(res.data))
  .catch((err) => console.error("Error fetching assignments:", err));


// Fetch student's submissions
        axios
            .get("http://localhost:8000/api/academics/submissions/", {
                headers: { Authorization: `Bearer ${token}` },
            })
            .then((res) => {
                const map = {};
                res.data.forEach((s) => {
                    if (s.assignment) {
                        map[s.assignment] = s.file_url || s.file;
                    }
                });
                setSubmissions(map);
            })
            .catch((err) => console.error("Error fetching submissions:", err));

// axios
//   .get("http://localhost:8000/api/academics/submissions/", {
//     headers: { Authorization: `Bearer ${token}` },
//   })
//   .then((res) => {
//     const map = {};
//     res.data.forEach((s) => {
//       if (s.assignment) {
//         map[s.assignment] = s.file_url || s.file;
//       }
//     });
//     setSubmissions(map);
//   })
//   .catch((err) => console.error("Error fetching submissions:", err));


    }, []);

    const handleFileChange = (assignmentId, e) => {
        setFiles({ ...files, [assignmentId]: e.target.files[0] });
    };

    const handleSubmit = (assignmentId) => {
        const file = files[assignmentId];
        if (!file) {
            alert("Please select a file first!");
            return;
        }


const formData = new FormData();
formData.append("assignment", assignmentId);
formData.append("file", file);

axios
  .post("http://localhost:8000/api/academics/submit/", formData, {
    headers: {
      "Content-Type": "multipart/form-data",
      Authorization: `Bearer ${localStorage.getItem("access")}`,
    },
  })
  .then((res) => {
    alert("✅ Assignment submitted successfully!");
    setSubmissions({ ...submissions, [assignmentId]: res.data.file_url });
    setFiles({ ...files, [assignmentId]: null });
  })
  .catch((err) => {
    console.error(err.response?.data || err.message);
    alert("❌ Error submitting assignment.");
  });


    };

    return (
        <> <BaseNavbar /> <div className="container mt-5"> <div className="card shadow p-4"> <h2 className="mb-4 text-center">📘 Your Assignments</h2>


            {assignments.length === 0 ? (
                <p className="text-center text-muted">No assignments yet.</p>
            ) : (
                <div className="table-responsive">
                    <table className="table table-striped table-bordered align-middle">
                        <thead className="table-dark">
                        <tr>
                            <th>Title</th>
                            <th>Description</th>
                            <th>Deadline</th>
                            <th>Download</th>
                            <th>Submit File</th>
                            <th>Submitted File</th>
                            <th>Action</th>
                        </tr>
                        </thead>
                        <tbody>
                        {assignments.map((a) => (
                            <tr key={a.id}>
                                <td>{a.title}</td>
                                <td>{a.description}</td>
                                <td>{new Date(a.deadline).toLocaleString()}</td>

                                {/* ✅ Download link for assignment */}
                                <td>
                                    {a.file ? (
                                        <a
                                            href={`http://localhost:8000${a.file}`}
                                            target="_blank"
                                            rel="noreferrer"
                                            className="btn btn-sm btn-outline-primary"
                                        >
                                            Download
                                        </a>
                                    ) : (
                                        "No file"
                                    )}
                                </td>

                                {/* ✅ Upload submission */}
                                <td>
                                    <input
                                        type="file"
                                        className="form-control"
                                        onChange={(e) => handleFileChange(a.id, e)}
                                        // disabled={submissions[a.id] && submissions[a.id] !== null}
                                    />
                                </td>

                                {/* ✅ View submitted file */}
                                <td>
                                    {submissions[a.id] ? (
                                        <a
                                            href={submissions[a.id]}
                                            target="_blank"
                                            rel="noreferrer"
                                            className="btn btn-sm btn-success"
                                        >
                                            View
                                        </a>
                                    ) : (
                                        <span className="text-muted">Not submitted</span>
                                    )}
                                </td>

                                {/* ✅ Submit button */}
                                <td>
                                    <button
                                        className="btn btn-sm btn-primary"
                                        onClick={() => handleSubmit(a.id)}
                                        // disabled={submissions[a.id] && submissions[a.id] !== null}
                                    >
                                        Submit
                                    </button>
                                </td>
                            </tr>
                        ))}
                        </tbody>
                    </table>
                </div>
            )}
        </div>
        </div>
        </>

);
}

export default Assignments;