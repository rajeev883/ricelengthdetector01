import {
  Microscope,
  ZoomIn,
  BarChart3,
  Clipboard,
  CloudLightning,
  SearchCheck,
} from "lucide-react";

const FeaturesAccuracy = () => {
  // Features with icons
  const features = [
    {
      icon: <Microscope size={36} className="text-leaf-600" />,
      title: "Length in Millimetres",
      description:
        "Fits a rotated rectangle to each grain, so the angle it lies at does not matter.",
    },
    {
      icon: <SearchCheck size={36} className="text-leaf-600" />,
      title: "Calibration",
      description:
        "A reference strip is used for calibration to accurately convert pixel measurements into real-world grain lengths.",
    },
    {
      icon: <ZoomIn size={36} className="text-leaf-600" />,
      title: "Multi-Grain Detection",
      description:
        "Ability to detect and measure multiple grains simultaneously in a single image.",
    },
    {
      icon: <BarChart3 size={36} className="text-leaf-600" />,
      title: "Statistical Analysis",
      description:
        "Reports the grain count and the percentage in each length category.",
    },
    {
      icon: <Clipboard size={36} className="text-leaf-600" />,
      title: "Classification",
      description:
        "Groups grains as short, medium or long relative to the longest grain in the photo.",
    },
    {
      icon: <CloudLightning size={36} className="text-leaf-600" />,
      title: "Desktop App",
      description:
        "Choose a photo and see the labelled grains next to the results.",
    },
  ];

  return (
    <section id="features" className="section bg-white">
      <div className="container">
        <div className="text-center mb-16 animated-element">
          <h2 className="text-3xl font-bold mb-4">Features</h2>
          <p className="max-w-2xl mx-auto text-gray-600">
            What the desktop app does with each photo.
          </p>
        </div>

        <div className="grid grid-cols-1 gap-16">
          <div className="space-y-12 animated-element">
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-8">
              {features.map((feature, index) => (
                <div
                  key={index}
                  className="flex flex-col items-center text-center p-4 rounded-lg hover:bg-rice-50 transition-colors"
                >
                  <div className="mb-3">{feature.icon}</div>
                  <h3 className="text-xl font-semibold mb-2">
                    {feature.title}
                  </h3>
                  <p className="text-gray-600">{feature.description}</p>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default FeaturesAccuracy;
