import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Login from "./pages/Login";
import Dashboard from "./pages/Dashboard";
import SetPassword from "./pages/SetPassword";

import CreateUser from "./pages/CreateUser";
import ViewUsers from "./pages/ViewUsers";
import Attendance from "./pages/Attendance";
import TeacherAssignments from "./pages/TeacherAssignments";
import Assignments from "./pages/Assignments";
import Results from "./pages/Results";
import Profile from "./pages/Profile";


function App() {
    return (
        <Router>
            <Routes>
                <Route path="/" element={<Login />} />
                <Route path="/dashboard" element={<Dashboard />} />
                <Route path="/set-password/:uid/:token" element={<SetPassword />} />
                <Route path="/profile" element={<Profile />} />

                {/* Admin */}
                <Route path="/create-user" element={<CreateUser />} />
                <Route path="/view-users" element={<ViewUsers />} />

                {/* Teacher */}
                <Route path="/attendance" element={<Attendance />} />
                <Route path="/teacher-assignments" element={<TeacherAssignments />} />

                {/* Student */}
                <Route path="/assignments" element={<Assignments />} />
                <Route path="/results" element={<Results />} />
            </Routes>
        </Router>
    );
}

export default App;