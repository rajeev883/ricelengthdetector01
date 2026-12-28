import React from "react";
import { Book } from "lucide-react";
import riceaqui from "../../assets/riceaqui.jpg";
const AboutPage = () => {
  return (
    <div className="pt-20">
      <section className="py-16 bg-rice-100">
        <div className="container">
          <div className="max-w-4xl mx-auto">
            <h1 className="text-4xl md:text-5xl font-bold mb-6 text-center">
              About the Project
            </h1>
            <p className="text-xl text-center text-gray-700 mb-8">
              Learn more about our Rice Grain Length Detection System and the
              working behind it.
            </p>
          </div>
        </div>
      </section>

      <section className="py-16 bg-white">
        <div className="container">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-12 items-center">
            <div>
              <h2 className="text-3xl font-bold mb-6">Project Overview</h2>
              <p className="text-lg text-gray-700 mb-4">
                The Rice Grain Length Detection System measures and classifies rice grains from a photo. It addresses the need for precise, efficient, and
                objective grain quality assessment in research and industry.
              </p>
              <p className="text-lg text-gray-700 mb-4">
                Traditional manual methods for measuring rice grains are
                time-consuming, prone to human error, and lack consistency. Our
                system automates this process using image processing with OpenCV.
              </p>
            </div>
            <div className="bg-rice-50 p-8 rounded-lg">
              <img src={riceaqui} className="h-full w-full rounded-lg "></img>
            </div>
          </div>
        </div>
      </section>

      <section className="py-16 bg-rice-50">
        <div className="container">
          <h2 className="text-3xl font-bold mb-12 text-center">Methodology</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="bg-white p-6 rounded-lg shadow-sm">
              <div className="flex justify-center mb-4">
                <div className="w-16 h-16 bg-leaf-100 flex items-center justify-center rounded-full">
                  <Book size={28} className="text-leaf-700" />
                </div>
              </div>
              <h3 className="text-xl font-semibold mb-3 text-center">
                Image Acquisition
              </h3>
              <p className="text-gray-700">
                Rice grains are placed on a contrasting background.
                A 10 mm reference strip goes on the left and the grains on the right.
              </p>
            </div>
            <div className="bg-white p-6 rounded-lg shadow-sm">
              <div className="flex justify-center mb-4">
                <div className="w-16 h-16 bg-leaf-100 flex items-center justify-center rounded-full">
                  <Book size={28} className="text-leaf-700" />
                </div>
              </div>
              <h3 className="text-xl font-semibold mb-3 text-center">
                Image Processing
              </h3>
              <p className="text-gray-700">
                The photo is converted to grayscale and thresholded. Edge detection and contours then pick out each grain, and an area filter removes specks.
              </p>
            </div>
            <div className="bg-white p-6 rounded-lg shadow-sm">
              <div className="flex justify-center mb-4">
                <div className="w-16 h-16 bg-leaf-100 flex items-center justify-center rounded-full">
                  <Book size={28} className="text-leaf-700" />
                </div>
              </div>
              <h3 className="text-xl font-semibold mb-3 text-center">
                Measurement & Analysis
              </h3>
              <p className="text-gray-700">
                A rotated rectangle is fitted to each grain to find its length in pixels. A 10 mm reference strip in the same photo converts pixels to millimetres.
              </p>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default AboutPage;
