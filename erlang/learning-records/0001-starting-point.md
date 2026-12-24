# Starting point: new to Erlang

No Erlang code existed in the Dojo before this course. The request (December 2026) was for language basics first, then supervisors and connection management, prompted by an article on WhatsApp.

**Evidence:** other courses here show related ground already covered: a single-threaded TCP web server in Rust (`rust/host/`), and Clojure's immutable data and sequences (`clojure/`). Neither proves depth, and nobody has reported back on an Erlang lesson yet.

**Implications:** lesson 0001 teaches syntax from zero but moves quickly. Processes get a lesson of their own (0002), because supervisors make no sense without links and state. Lesson 0004 can build on the idea of a listening socket. The next steps, once these are done, are keeping messages safe through a crash, and two nodes talking to each other.
