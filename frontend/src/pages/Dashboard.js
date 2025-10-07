// src/pages/Dashboard.js
import React, { useEffect, useState } from "react";
import BaseNavbar from "../components/BaseNavbar";
import axios from "axios";

const Dashboard = () => {
    const role = localStorage.getItem("role");
    const firstName = localStorage.getItem("first_name");
    const lastName = localStorage.getItem("last_name");
    const token = localStorage.getItem("access");

    const [stats, setStats] = useState({
        total_users: 0,
        total_teachers: 0,
        total_students: 0,
    });
    const [activities, setActivities] = useState([]);

    // Fetch admin stats
    useEffect(() => {
        if (role === "admin") {
            axios
                .get("http://127.0.0.1:8000/api/users/admin-stats/", {
                    headers: { Authorization: `Bearer ${token}` },
                })
                .then((res) => setStats(res.data))
                .catch(() => console.log("Failed to load stats"));
        }
    }, [role, token]);

    // Fetch recent activities
    useEffect(() => {
        if (role === "admin") {
            axios
                .get("http://127.0.0.1:8000/api/users/recent-activities/", {
                    headers: { Authorization: `Bearer ${token}` },
                })
                .then((res) => setActivities(res.data))
                .catch(() => console.log("Failed to load activities"));
        }
    }, [role, token]);

    return (
        <div className="min-h-screen bg-gray-100">
            <BaseNavbar />

            <div className="container py-5">
                <h2 className="text-3xl fw-bold mb-4 text-center">
                    Welcome, {firstName} {lastName}
                </h2>

                {/* Admin Dashboard */}
                {role === "admin" && (
                    <>
                        {/* Stats Section */}
                        <div className="row g-4 mb-5">
                            <div className="col-md-4">
                                <div className="card text-center shadow">
                                    <div className="card-body">
                                        <h5 className="card-title text-primary">Total Users</h5>
                                        <p className="display-6 fw-bold">{stats.total_users}</p>
                                    </div>
                                </div>
                            </div>
                            <div className="col-md-4">
                                <div className="card text-center shadow">
                                    <div className="card-body">
                                        <h5 className="card-title text-success">Total Teachers</h5>
                                        <p className="display-6 fw-bold">{stats.total_teachers}</p>
                                    </div>
                                </div>
                            </div>
                            <div className="col-md-4">
                                <div className="card text-center shadow">
                                    <div className="card-body">
                                        <h5 className="card-title text-warning">Total Students</h5>
                                        <p className="display-6 fw-bold">{stats.total_students}</p>
                                    </div>
                                </div>
                            </div>
                        </div>

                        {/* Recent Activity */}
                        <div className="card shadow mb-5">
                            <div className="card-header bg-dark text-white">
                                <h4 className="mb-0">Recent Activity</h4>
                            </div>
                            <div className="card-body" style={{ maxHeight: "300px", overflowY: "auto" }}>
                                {activities.length > 0 ? (
                                    <ul className="list-group list-group-flush">
                                        {activities.map((a, index) => (
                                            <li key={index} className="list-group-item d-flex justify-content-between">
                                                <div>
                                                    <strong>{a.user}</strong> – {a.action}
                                                </div>
                                                <small className="text-muted">
                                                    {new Date(a.timestamp).toLocaleString()}
                                                </small>
                                            </li>
                                        ))}
                                    </ul>
                                ) : (
                                    <p className="text-muted text-center mb-0">
                                        No recent activity available.
                                    </p>
                                )}
                            </div>
                        </div>
                    </>
                )}

                {/* Teacher Dashboard */}
                {role === "teacher" && (
                    // <p className="text-center fs-5">Welcome to the Teacher Dashboard!</p>

                    <>
                        {/* Stats */}
                        <div className="row g-4 mb-5">
                            <div className="col-md-6">
                                <div className="card text-center shadow-sm border-0">
                                    <div className="card-body">
                                        <h5 className="text-primary">Total Classes</h5>
                                        <h2>1</h2>
                                    </div>
                                </div>
                            </div>
                            <div className="col-md-6">
                                <div className="card text-center shadow-sm border-0">
                                    <div className="card-body">
                                        <h5 className="text-success">Assignments Given</h5>
                                        <h2>0</h2>
                                    </div>
                                </div>
                            </div>
                            {/*<div className="col-md-4">*/}
                            {/*    <div className="card text-center shadow-sm border-0">*/}
                            {/*        <div className="card-body">*/}
                            {/*            <h5 className="text-warning">Students Taught</h5>*/}
                            {/*            <h2>120</h2>*/}
                            {/*        </div>*/}
                            {/*    </div>*/}
                            {/*</div>*/}
                        </div>

                        {/* Upcoming Classes */}
                        <div className="card shadow">
                            <div className="card-header bg-dark text-white">
                                <h4 className="mb-0">Upcoming Classes</h4>
                            </div>
                            <div className="card-body">
                                <table className="table table-striped">
                                    {/*<thead>*/}
                                    {/*<tr>*/}
                                    {/*    <th>Subject</th>*/}
                                    {/*    <th>Class</th>*/}
                                    {/*    <th>Time</th>*/}
                                    {/*</tr>*/}
                                    {/*</thead>*/}
                                    <tbody>
                                    <tr>
                                        <td>No Classes</td>
                                    </tr>
                                    {/*<tr>*/}
                                    {/*    <td>Physics</td>*/}
                                    {/*    <td>Form 3B</td>*/}
                                    {/*    <td>1:00 PM</td>*/}
                                    {/*</tr>*/}
                                    </tbody>
                                </table>
                            </div>
                        </div>
                    </>
                )}


                {/* Student Dashboard */}
                {role === "student" && (
                    <>
                    {/*<p className="text-center fs-5">Welcome to the Student Dashboard!</p>*/}
                {/* Overview */}
                <div className="row g-4 mb-5">
                    <div className="col-md-6">
                        <div className="card text-center shadow-sm border-0">
                            <div className="card-body">
                                <h5 className="text-primary">Courses Enrolled</h5>
                                <h2>1</h2>
                            </div>
                        </div>
                    </div>
                    <div className="col-md-6">
                        <div className="card text-center shadow-sm border-0">
                            <div className="card-body">
                                <h5 className="text-success">Pending Assignments</h5>
                                <h2>0</h2>
                            </div>
                        </div>
                    </div>
                    {/*<div className="col-md-4">*/}
                    {/*    <div className="card text-center shadow-sm border-0">*/}
                    {/*        <div className="card-body">*/}
                    {/*            <h5 className="text-warning">Average Grade</h5>*/}
                    {/*            <h2>B+</h2>*/}
                    {/*        </div>*/}
                    {/*    </div>*/}
                    {/*</div>*/}
                </div>

                {/* Announcements */}
                <div className="card shadow">
                    <div className="card-header bg-dark text-white">
                        <h4 className="mb-0">Recent Announcements</h4>
                    </div>
                    <div className="card-body">
                        <ul className="list-group list-group-flush">
                            <li className="list-group-item">
                                No New Announcements
                            </li>
                            {/*<li className="list-group-item">*/}
                            {/*    🧮 New Math assignment uploaded.*/}
                            {/*</li>*/}
                            {/*<li className="list-group-item">*/}
                            {/*    🎓 Career day event this Friday.*/}
                            {/*</li>*/}
                        </ul>
                    </div>
                </div>
            </>
                )}
            </div>
        </div>
    );
};

export default Dashboard;
