import React from "react";

const CourseCard = ({ course }) => {
  return (
    <div className="bg-white rounded-xl shadow-sm hover:shadow-lg transition-all duration-300 border border-gray-200 flex flex-col overflow-hidden">
      {/* Thumbnail */}
      <img
        src={course.thumbnail}
        alt={course.title}
        className="w-full h-48 object-cover"
      />

      {/* Content */}
      <div className="p-5 flex flex-col justify-between flex-1">
        {/* Title */}
        <h2 className="text-lg font-bold text-gray-800 mb-2 line-clamp-2">
          {course.title}
        </h2>

        {/* Description */}
        <p className="text-sm text-gray-600 mb-3 line-clamp-3">
          {course.description}
        </p>

        {/* Instructor + Category */}
        <div className="text-xs text-gray-500 mb-4">
          <span className="block">
            <strong className="text-gray-700">Instructor:</strong> {course.channel}
          </span>
          <span className="block">
            <strong className="text-gray-700">Category:</strong> {course.search_query}
          </span>
          <span className="block">
            <strong className="text-gray-700">Published:</strong> {course.published_at}
          </span>
        </div>

        {/* Action Buttons */}
        <div className="mt-auto flex justify-between items-center">
          <a
            href={`https://www.youtube.com/watch?v=${course.video_id}`}
            target="_blank"
            rel="noopener noreferrer"
            className="text-sm text-white bg-blue-600 hover:bg-blue-700 px-4 py-2 rounded-md transition font-medium"
          >
            Watch Now
          </a>

          <span className="text-xs text-gray-400">
            YouTube ID: {course.video_id}
          </span>
        </div>
      </div>
    </div>
  );
};

export default CourseCard;
