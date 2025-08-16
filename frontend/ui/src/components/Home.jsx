// src/pages/Home.jsx
import React from "react";
import { Link } from "react-router-dom";

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-b from-white via-gray-100 to-gray-200">

      <section className="text-center px-4 py-16">
        <h2 className="text-4xl font-bold text-gray-800 mb-4">
          Personalized Learning for Everyone
        </h2>
        <p className="text-gray-600 text-lg mb-6">
          Discover tailored courses, track your progress, and achieve your goals at your own pace.
        </p>
        <Link
          to="/signup"
          className="px-6 py-3 bg-blue-600 text-white font-medium rounded-full hover:bg-blue-700 transition"
        >
          Get Started
        </Link>
      </section>

      <section className="py-12 bg-white">
        <div className="max-w-6xl mx-auto grid grid-cols-1 md:grid-cols-3 gap-8 px-4">
          <div className="p-6 rounded-lg shadow hover:shadow-lg transition bg-blue-50">
            <h3 className="text-xl font-semibold text-blue-700 mb-2">Smart Recommendations</h3>
            <p className="text-gray-600">AI suggests the right content based on your learning style.</p>
          </div>
          <div className="p-6 rounded-lg shadow hover:shadow-lg transition bg-green-50">
            <h3 className="text-xl font-semibold text-green-700 mb-2">Progress Tracking</h3>
            <p className="text-gray-600">Visual dashboards help you monitor your goals and milestones.</p>
          </div>
          <div className="p-6 rounded-lg shadow hover:shadow-lg transition bg-yellow-50">
            <h3 className="text-xl font-semibold text-yellow-700 mb-2">Interactive Lessons</h3>
            <p className="text-gray-600">Engage with quizzes, flashcards, and video explanations.</p>
          </div>
        </div>
      </section>

    </div>
  );
}
