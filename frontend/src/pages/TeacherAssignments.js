// TeacherAssignments.js
import React, { useEffect, useState } from "react";
import axios from "axios";
import BaseNavbar from "../components/BaseNavbar";

function TeacherAssignments() {
    const [assignments, setAssignments] = useState([]);
    const [classGroups, setClassGroups] = useState([]);
    const [newAssignment, setNewAssignment] = useState({
        title: "",
        description: "",
        deadline: "",
        class_group: ""
    });
    const [file, setFile] = useState(null);
    const [submissions, setSubmissions] = useState({});
    const [openSubs, setOpenSubs] = useState({});
    const [message, setMessage] = useState("");
    const token = localStorage.getItem("access") || localStorage.getItem("token");

    const toArray = (resData) => {
        if (Array.isArray(resData)) return resData;
        if (resData && resData.results && Array.isArray(resData.results)) return resData.results;
        return [];
    };

    useEffect(() => {
        axios.get("http://localhost:8000/api/academics/classgroups/", {
            headers: token ? { Authorization: `Bearer ${token}` } : {}
        })
            .then((res) => setClassGroups(toArray(res.data)))
            .catch(() => setMessage("Failed to load class groups (check auth)."));
    }, [token]);

    useEffect(() => {
        axios.get("http://localhost:8000/api/academics/assignments/", {
            headers: token ? { Authorization: `Bearer ${token}` } : {}
        })
            .then((res) => setAssignments(toArray(res.data)))
            .catch(() => setMessage("Failed to load assignments (check auth)."));
    }, [token]);

    const handleChange = (e) => {
        setNewAssignment({ ...newAssignment, [e.target.name]: e.target.value });
    };

    const handleFileChange = (e) => {
        setFile(e.target.files?.[0] || null);
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            const fd = new FormData();
            fd.append("title", newAssignment.title);
            fd.append("description", newAssignment.description);
            fd.append("deadline", newAssignment.deadline);
            fd.append("class_group", newAssignment.class_group);
            if (file) fd.append("file", file);

            const res = await axios.post("http://localhost:8000/api/academics/assignments/", fd, {
                headers: token ? { Authorization: `Bearer ${token}` } : {}
            });

            setAssignments((prev) => [...prev, res.data]);
            setNewAssignment({ title: "", description: "", deadline: "", class_group: "" });
            setFile(null);
            setMessage("✅ Assignment created successfully!");
        } catch {
            setMessage("❌ Error creating assignment.");
        }
    };

    const handleViewSubmissions = async (assignmentId) => {
        if (openSubs[assignmentId]) {
            setOpenSubs((prev) => ({ ...prev, [assignmentId]: false }));
            return;
        }
        if (submissions[assignmentId]) {
            setOpenSubs((prev) => ({ ...prev, [assignmentId]: true }));
            return;
        }
        try {
            const res = await axios.get("http://localhost:8000/api/academics/submissions/", {
                headers: token ? { Authorization: `Bearer ${token}` } : {}
            });
            const allSubs = toArray(res.data);
            const filtered = allSubs.filter((s) =>
                s.assignment === assignmentId ||
                s.assignment?.id === assignmentId ||
                s.assignment_id === assignmentId
            );
            setSubmissions((prev) => ({ ...prev, [assignmentId]: filtered }));
            setOpenSubs((prev) => ({ ...prev, [assignmentId]: true }));
        } catch {
            setMessage("❌ Failed to load submissions.");
        }
    };

    const makeFileUrl = (filePath) => {
        if (!filePath) return null;
        if (filePath.startsWith("http://") || filePath.startsWith("https://")) return filePath;
        return `http://localhost:8000${filePath.startsWith("/") ? filePath : `/${filePath}`}`;
    };

    return (


        <div>

            <BaseNavbar />


            <div className="container mt-4">
            <h2 className="mb-3">📘 Assignments</h2>
            {message && <div className="alert alert-info">{message}</div>}

            {/* Create Assignment Form */}
            <div className="card shadow mb-4">
                <div className="card-body">
                    <h5 className="card-title">Create New Assignment</h5>
                    <form onSubmit={handleSubmit}>
                        <div className="mb-3">
                            <label className="form-label">Title</label>
                            <input
                                name="title"
                                className="form-control"
                                placeholder="Enter title"
                                value={newAssignment.title}
                                onChange={handleChange}
                                required
                            />
                        </div>

                        <div className="mb-3">
                            <label className="form-label">Description</label>
                            <textarea
                                name="description"
                                className="form-control"
                                placeholder="Enter description"
                                value={newAssignment.description}
                                onChange={handleChange}
                            />
                        </div>

                        <div className="mb-3">
                            <label className="form-label">Deadline</label>
                            <input
                                type="datetime-local"
                                name="deadline"
                                className="form-control"
                                value={newAssignment.deadline}
                                onChange={handleChange}
                                required
                            />
                        </div>

                        <div className="mb-3">
                            <label className="form-label">Class Group</label>
                            <select
                                name="class_group"
                                className="form-select"
                                value={newAssignment.class_group}
                                onChange={handleChange}
                                required
                            >
                                <option value="">-- Select Class Group --</option>
                                {classGroups.map((cg) => (
                                    <option key={cg.id} value={cg.id}>
                                        {`Year ${cg.year} - ${cg.department}`}
                                    </option>
                                ))}
                            </select>
                        </div>

                        <div className="mb-3">
                            <label className="form-label">Upload File</label>
                            <input type="file" className="form-control" onChange={handleFileChange} />
                        </div>

                        <button type="submit" className="btn btn-primary">
                            Create Assignment
                        </button>
                    </form>
                </div>
            </div>

            {/* Assignments List */}
            <h3 className="mb-3">Existing Assignments</h3>
            {assignments.length > 0 ? (
                assignments.map((a) => {
                    const cgId = typeof a.class_group === "object" ? a.class_group.id : a.class_group;
                    const cg = classGroups.find((c) => c.id === cgId);
                    return (
                        <div className="card mb-3" key={a.id}>
                            <div className="card-body">
                                <h5 className="card-title">{a.title}</h5>
                                <p className="card-text">{a.description}</p>
                                <p>
                                    <strong>Due:</strong>{" "}
                                    {a.deadline ? new Date(a.deadline).toLocaleString() : "N/A"}
                                </p>
                                <p>
                                    <strong>Classgroup:</strong>{" "}
                                    {cg ? `Year ${cg.year} - ${cg.department}` : cgId || "N/A"}
                                </p>

                                <button
                                    className="btn btn-outline-secondary btn-sm"
                                    onClick={() => handleViewSubmissions(a.id)}
                                >
                                    {openSubs[a.id] ? "Hide Submissions" : "View Submissions"}
                                </button>

                                {openSubs[a.id] && (
                                    <div className="mt-3">
                                        {submissions[a.id]?.length > 0 ? (
                                            <ul className="list-group">
                                                {submissions[a.id].map((s) => {
                                                    const studentName =
                                                        s.student_name ||
                                                        s.student?.first_name ||
                                                        s.student?.email ||
                                                        s.student_email ||
                                                        "Student";
                                                    const fileUrl = makeFileUrl(s.file || s.file_url || s.upload || "");
                                                    return (
                                                        <li
                                                            key={s.id}
                                                            className="list-group-item d-flex justify-content-between align-items-center"
                                                        >
                                                            <div>
                                                                <strong>{studentName}</strong> <br />
                                                                <small>
                                                                    Submitted:{" "}
                                                                    {s.submitted_at
                                                                        ? new Date(s.submitted_at).toLocaleString()
                                                                        : "N/A"}
                                                                </small>
                                                            </div>
                                                            <div>
                                                                {fileUrl ? (
                                                                    <a
                                                                        href={fileUrl}
                                                                        className="btn btn-sm btn-success"
                                                                        target="_blank"
                                                                        rel="noopener noreferrer"
                                                                    >
                                                                        Download
                                                                    </a>
                                                                ) : (
                                                                    <span className="text-muted">No file</span>
                                                                )}
                                                            </div>
                                                        </li>
                                                    );
                                                })}
                                            </ul>
                                        ) : (
                                            <p className="text-muted mt-2">No submissions yet.</p>
                                        )}
                                    </div>
                                )}
                            </div>
                        </div>
                    );
                })
            ) : (
                <div className="alert alert-warning">No assignments found.</div>
            )}
        </div>
        </div>
    );
}

export default TeacherAssignments;
