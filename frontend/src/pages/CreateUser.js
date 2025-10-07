import React, { useState, useEffect } from "react";
import axios from "axios";
import BaseNavbar from "../components/BaseNavbar";


function CreateUser() {
    const [formData, setFormData] = useState({
        email: "",
        first_name: "",
        last_name: "",
        role: "student",
        department: "",
        classgroup: ""
    });

    const [departments] = useState([
        "Administration",
        "Teaching Staff",
        "Javascript",
        "Python",
        "Kotlin",
        "HTML"
    ]);

    const [classGroups, setClassGroups] = useState([]);

    // Fetch ClassGroups from backend
    useEffect(() => {
        axios.get("http://localhost:8000/api/academics/classgroups/")
            .then((res) => setClassGroups(res.data))
            .catch((err) => console.error("Error fetching classgroups:", err));
    }, []);

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData({
            ...formData,
            [name]: name === "classgroup" ? parseInt(value, 10) : value
        });
    };

    const handleSubmit = (e) => {
        e.preventDefault();
        let dataToSend = { ...formData };

        if (formData.role !== "student") {
            delete dataToSend.classgroup;
        }

        if (formData.role === "student" && !formData.classgroup) {
            alert("Please select a class group for the student.");
            return;
        }

        if (dataToSend.classgroup) {
            dataToSend.class_group = dataToSend.classgroup;
            delete dataToSend.classgroup;
        }

        axios.post("http://localhost:8000/api/users/create/", dataToSend, {
            headers: {
                "Content-Type": "application/json",
                Authorization: `Bearer ${localStorage.getItem("access")}`
            }
        })
            .then((res) => {
                alert("User created successfully!");
                setFormData({
                    email: "",
                    first_name: "",
                    last_name: "",
                    role: "student",
                    department: "",
                    classgroup: ""
                });
            })
            .catch((err) => {
                console.error(err.response?.data || err.message);
                if (err.response?.status === 401) {
                    alert("Unauthorized. Please login again.");
                } else {
                    alert("Error creating user.");
                }
            });
    };

    return (

        <div>

            <BaseNavbar />

            <div className="container mt-4">
            <div className="card shadow p-4">
                <h3 className="mb-4">Create New User</h3>
                <form onSubmit={handleSubmit}>

                    {/* Email */}
                    <div className="mb-3">
                        <label className="form-label">Email</label>
                        <input
                            type="email"
                            name="email"
                            className="form-control"
                            placeholder="Enter email"
                            value={formData.email}
                            onChange={handleChange}
                            required
                        />
                    </div>

                    {/* First Name */}
                    <div className="mb-3">
                        <label className="form-label">First Name</label>
                        <input
                            type="text"
                            name="first_name"
                            className="form-control"
                            placeholder="Enter first name"
                            value={formData.first_name}
                            onChange={handleChange}
                            required
                        />
                    </div>

                    {/* Last Name */}
                    <div className="mb-3">
                        <label className="form-label">Last Name</label>
                        <input
                            type="text"
                            name="last_name"
                            className="form-control"
                            placeholder="Enter last name"
                            value={formData.last_name}
                            onChange={handleChange}
                            required
                        />
                    </div>

                    {/* Role dropdown */}
                    <div className="mb-3">
                        <label className="form-label">Role</label>
                        <select
                            name="role"
                            className="form-select"
                            value={formData.role}
                            onChange={handleChange}
                            required
                        >
                            <option value="student">Student</option>
                            <option value="teacher">Teacher</option>
                            <option value="admin">Admin</option>
                        </select>
                    </div>

                    {/* Department dropdown */}
                    <div className="mb-3">
                        <label className="form-label">Department</label>
                        <select
                            name="department"
                            className="form-select"
                            value={formData.department}
                            onChange={handleChange}
                            required
                        >
                            <option value="">-- Select Department --</option>
                            {departments.map((dept, idx) => (
                                <option key={idx} value={dept}>{dept}</option>
                            ))}
                        </select>
                    </div>

                    {/* Classgroup dropdown (only when student) */}
                    {formData.role === "student" && (
                        <div className="mb-3">
                            <label className="form-label">Class Group</label>
                            <select
                                name="classgroup"
                                className="form-select"
                                value={formData.classgroup}
                                onChange={handleChange}
                                required
                            >
                                <option value="">-- Select Class Group --</option>
                                {classGroups.map((cg) => (
                                    <option key={cg.id} value={cg.id}>
                                        {cg.department} - Year {cg.year}
                                    </option>
                                ))}
                            </select>
                        </div>
                    )}

                    {/* Submit Button */}
                    <button type="submit" className="btn btn-primary w-100">
                        Create User
                    </button>
                </form>
            </div>
        </div>

        </div>
    );
}

export default CreateUser;
