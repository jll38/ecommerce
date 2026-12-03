import React from "react";
import { Link } from "react-router-dom";

export default function MainNav() {
  const navLinks = [
    {
      label: "New Arrivals",
      href: "/new-arrivals",
    },
    {
      label: "Tops",
      href: "/tops",
    },
    {
      label: "Bottoms",
      href: "/bottoms",
    },
    {
      label: "Shoes",
      href: "/shoes",
    },
    {
      label: "Sale",
      href: "/sale",
    },
  ];
  return (
    <nav id="main-nav">
      <ul>
        {navLinks.map((link) => (
          <li key={link.label}>
            <Link to={link.href}>{link.label}</Link>
          </li>
        ))}
      </ul>
    </nav>
  );
}
