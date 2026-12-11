import { useEffect } from "react";
import { Link, Route, Routes, useLocation } from "react-router-dom";
import Header from "./components/Header";
import Footer from "./components/Footer";
import WhatsAppButton from "./components/WhatsAppButton";
import { trackPageView } from "./analytics";
import Home from "./pages/Home";
import Packages from "./pages/Packages";
import PackageDetail from "./pages/PackageDetail";
import About from "./pages/About";
import Contact from "./pages/Contact";
import ThankYou from "./pages/ThankYou";
import Policies from "./pages/Policies";
import Planner from "./pages/Planner";
import Quiz from "./pages/Quiz";
import RoomNew from "./pages/RoomNew";
import Room from "./pages/Room";
import QuoteCheck from "./pages/QuoteCheck";
import Search from "./pages/Search";
import Faq from "./pages/Faq";
import Reviews from "./pages/Reviews";
import Consultants from "./pages/Consultants";
import BookCall from "./pages/BookCall";
import Unsubscribe from "./pages/Unsubscribe";
import Offers from "./pages/Offers";
import OfferDetail from "./pages/OfferDetail";
import LeavePlanner from "./pages/LeavePlanner";
import CostSimulator from "./pages/CostSimulator";
import Destinations from "./pages/Destinations";
import DestinationDetail from "./pages/DestinationDetail";
import DestinationFinder from "./pages/DestinationFinder";
import Account from "./pages/Account";
import PlanningTools from "./pages/PlanningTools";

function RouteEffects() {
  const { pathname, hash } = useLocation();
  useEffect(() => {
    if (!hash) window.scrollTo(0, 0);
    trackPageView(pathname);
  }, [pathname]);
  return null;
}

export default function App() {
  return (
    <>
      <RouteEffects />
      <a className="skip-link" href="#main">Skip to content</a>
      <Header />
      <main id="main" tabIndex="-1">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/packages" element={<Packages />} />
          <Route path="/packages/:slug" element={<PackageDetail />} />
          <Route path="/about" element={<About />} />
          <Route path="/contact" element={<Contact />} />
          <Route path="/thank-you" element={<ThankYou />} />
          <Route path="/policies" element={<Policies />} />
          <Route path="/plan" element={<Planner />} />
          <Route path="/planning-tools" element={<PlanningTools />} />
          <Route path="/quiz" element={<Quiz />} />
          <Route path="/rooms/new" element={<RoomNew />} />
          <Route path="/room/:code" element={<Room />} />
          <Route path="/check-my-quote" element={<QuoteCheck />} />
          <Route path="/search" element={<Search />} />
          <Route path="/faq" element={<Faq />} />
          <Route path="/reviews" element={<Reviews />} />
          <Route path="/consultants" element={<Consultants />} />
          <Route path="/book-call" element={<BookCall />} />
          <Route path="/unsubscribe" element={<Unsubscribe />} />
          <Route path="/offers" element={<Offers />} />
          <Route path="/offers/:slug" element={<OfferDetail />} />
          <Route path="/leave-planner" element={<LeavePlanner />} />
          <Route path="/cost-simulator" element={<CostSimulator />} />
          <Route path="/destinations" element={<Destinations />} />
          <Route path="/destinations/:slug" element={<DestinationDetail />} />
          <Route path="/find" element={<DestinationFinder />} />
          <Route path="/account" element={<Account />} />
          <Route path="*" element={<div className="wrap section"><p>Page not found. <Link className="link" to="/">Go home</Link></p></div>} />
        </Routes>
      </main>
      <Footer />
      <WhatsAppButton variant="floating" label="WhatsApp us" message="Hi ASI Global Travel, I have a question." />
    </>
  );
}
