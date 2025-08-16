import React, { useState, useEffect } from "react";
import axios from "axios";
import CourseCard from "./CourseCard";
import { FontAwesomeIcon } from "@fortawesome/react-fontawesome";
import { fas } from "@fortawesome/free-solid-svg-icons";
import { library } from "@fortawesome/fontawesome-svg-core";

library.add(fas);

const Courses = () => {
  const [courses, setCourses] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchQuery, setSearchQuery] = useState("");
  const [currentPage, setCurrentPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);

  const fetchCourses = async (page = 1, query = "") => {
    try {
      const response = await axios.get("http://127.0.0.1:8000/api/courses/", {
        params: {
          page,
          search: query,
        },
      });
      const data = response.data;
      setCourses(data.results || []);
      setTotalPages(Math.ceil(data.count / 10));
      setLoading(false);
    } catch (error) {
      console.error("Failed to fetch courses", error);
      setCourses([]);
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchCourses(currentPage, searchQuery);
  }, [currentPage, searchQuery]);

  const handlePrevious = () => {
    if (currentPage > 1) setCurrentPage(currentPage - 1);
  };

  const handleNext = () => {
    if (currentPage < totalPages) setCurrentPage(currentPage + 1);
  };

  if (loading) return <p className="text-center mt-8">Loading courses...</p>;

  return (
    <div className="bg-gradient-to-b white min-h-screen">
      {/* Search Section */}
      <div className="text-center py-12">
        <h1 className="text-3xl font-bold mb-6">
          Hello, What Do You Want To Learn?
        </h1>

        <div className="flex items-center justify-center max-w-2xl mx-auto mb-4">
          <input
            type="text"
            placeholder="Search courses..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full px-4 py-3 border border-gray-300 rounded-l-lg focus:outline-none focus:ring-2 focus:ring-green-500"
          />
          <span className="px-4 py-3 bg-green-600 text-white rounded-r-lg cursor-pointer">
            <FontAwesomeIcon icon={["fas", "magnifying-glass"]} />
          </span>
        </div>

        {/* Filter Buttons */}
        <div className="flex justify-center gap-3 flex-wrap">
          <button className="px-4 py-2 bg-green-600 text-white rounded-lg">
            Nation SkillUp
          </button>
        </div>
      </div>

      {/* Course Cards */}
      <div className="px-6 md:px-16 grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
        {courses.length > 0 ? (
          courses.map((course, index) => (
            <CourseCard key={index} course={course} />
          ))
        ) : (
          <p className="col-span-full text-center text-gray-500">
            No courses found.
          </p>
        )}
      </div>

      {/* Pagination */}
      <div className="flex justify-center items-center mt-8 space-x-4 pb-12">
        <button
          onClick={handlePrevious}
          disabled={currentPage === 1}
          className="px-4 py-2 bg-gray-200 rounded hover:bg-gray-300 disabled:opacity-50 cursor-pointer"
        >
          Previous
        </button>
        <span className="font-semibold text-lg">Page {currentPage}</span>
        <button
          onClick={handleNext}
          disabled={currentPage === totalPages}
          className="px-4 py-2 bg-gray-200 rounded hover:bg-gray-300 disabled:opacity-50 cursor-pointer"
        >
          Next
        </button>
      </div>
    </div>
  );
};

export default Courses;
