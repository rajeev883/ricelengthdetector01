import AboutPage from "../components/About";

const ContactPage = () => {
  return (
    <>
      <AboutPage />

      <section className="py-16 bg-white">
        <div className="container">
          <div className="max-w-4xl mx-auto">
            <h2 className="text-3xl font-bold mb-8 text-center">
              Frequently Asked Questions
            </h2>
            <div className="space-y-6">
              <div className="bg-rice-50 p-6 rounded-lg">
                <h3 className="text-xl font-semibold mb-2">What do I need to take a photo?</h3>
                <p className="text-gray-700">A plain light background, even lighting, and a dark 10 mm reference strip on the left with the grains on the right.</p>
              </div>
              <div className="bg-rice-50 p-6 rounded-lg">
                <h3 className="text-xl font-semibold mb-2">Can it identify rice varieties?</h3>
                <p className="text-gray-700">No. It measures grain length and groups grains by length. It does not identify the variety.</p>
              </div>
              <div className="bg-rice-50 p-6 rounded-lg">
                <h3 className="text-xl font-semibold mb-2">How are millimetres calculated?</h3>
                <p className="text-gray-700">The length of the 10 mm reference strip in pixels gives the scale, and each grain in the same photo is converted with it.</p>
              </div>
              <div className="bg-rice-50 p-6 rounded-lg">
                <h3 className="text-xl font-semibold mb-2">What are the known limits?</h3>
                <p className="text-gray-700">Grains must not touch or overlap, and very bright or dark lighting can cause missed grains.</p>
              </div>
            </div>
          </div>
        </div>
      </section>
    </>
  );
};

export default ContactPage;
