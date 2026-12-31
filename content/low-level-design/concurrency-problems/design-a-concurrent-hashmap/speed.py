"""Calls per second of five maps with 1 to 10 threads. Run it with: python3 speed.py
It starts build/Speed.java, which uses build/StripedMap.java and build/SignMap.java."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
import java
sys.exit(java.run("Speed", options=("-XX:+UseParallelGC", "-Xms3g", "-Xmx3g")))
