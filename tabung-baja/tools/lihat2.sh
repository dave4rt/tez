# tools/lihat2.sh out.jpg cols height ranges... : quick sheet of ranges of the film (COMP=Film)
o=$1; c=$2; h=$3; shift 3; d=out/q_$$; node tools/cepat.mjs $d "$@" 2>&1 | sort | uniq -c | head -8; python3 tools/lembar.py $o $c $h $(ls $d/*.jpg); rm -r $d
