// src/components/NavLinks.js
import React from "react";
import { Link } from "react-router-dom";

const NavLinks = ({ role }) => {
    if (role === "admin") {
        return (
            <>
                <li className="nav-item">
                    <Link className="nav-link" to="/create-user">Create User</Link>
                </li>
                {/*<li className="nav-item">*/}
                {/*    <Link className="nav-link" to="/view-users">View Users</Link>*/}
                {/*</li>*/}
                <li className="nav-item">
                    <Link className="nav-link" to="/profile">Profile</Link>
                </li>
            </>
        );
    }

    if (role === "teacher") {
        return (
            <>
                {/*<li className="nav-item">*/}
                {/*    <Link className="nav-link" to="/attendance">Attendance</Link>*/}
                {/*</li>*/}
                <li className="nav-item">
                    <Link className="nav-link" to="/teacher-assignments">Assignments</Link>
                </li>
                <li className="nav-item">
                    <Link className="nav-link" to="/profile">Profile</Link>
                </li>
            </>
        );
    }

    if (role === "student") {
        return (
            <>
                <li className="nav-item">
                    <Link className="nav-link" to="/assignments">Assignments</Link>
                </li>
                {/*<li className="nav-item">*/}
                {/*    <Link className="nav-link" to="/results">Results</Link>*/}
                {/*</li>*/}
                <li className="nav-item">
                    <Link className="nav-link" to="/profile">Profile</Link>
                </li>
            </>
        );
    }

    return null;
};

export default NavLinks;
