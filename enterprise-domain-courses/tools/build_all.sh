#!/bin/bash
# Build every course spec into its domain folder.
cd "$(dirname "$0")"
R=../..
declare -A DIR=( [hr]=01-HR-Human-Capital-Capability-Academy-Workforce-Monday [cx]=02-CRM-Customer-Experience-Capability-Academy-Revenue-Tuesday
 [fi]=03-FI-Finance-Capability-Academy-Finance-Wednesday [proc]=04-PROC-Procurement-Capability-Academy-Procurement-Thursday
 [scm]=05-SCM-Supply-Chain-Management-Capability-Academy-Supply-Chain-Friday [btm]=06-BTM-Business-Transformation-Capability-Academy-Transformation-Saturday
 [lit]=07-LIT-Leadership-and-Identity-Transformation-Capability-Academy-Source-Sunday )
declare -A NAME=( [hr]=HR [cx]=CX [fi]=Finance [proc]=Procurement [scm]=Supply-Chain [btm]=Transformation [lit]=Leadership )
for d in ${@:-hr cx fi proc scm btm lit}; do for f in consulting architect; do
  F=${f^}; OUT=$R/${DIR[$d]}/${NAME[$d]}-$F-3-Day-Course
  rm -rf "$OUT"; python3 build_course.py ${d}_$f "$OUT" || echo "FAILED ${d}_$f"
done; done
