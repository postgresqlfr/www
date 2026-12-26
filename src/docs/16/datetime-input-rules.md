<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>B.1. Interprétation des Date/Heure saisies</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="datetime-appendix.html" title="Annexe B. Support de date/heure" /><link rel="next" href="datetime-invalid-input.html" title="B.2. Gestion des horodatages ambigus ou invalides" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="datetime-appendix.html">Support de date/heure</a></span> » <span class="breadcrumb-node">Interprétation des Date/Heure saisies</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datetime-appendix.html" title="Annexe B. Support de date/heure">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datetime-appendix.html" title="Annexe B. Support de date/heure">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datetime-invalid-input.html" title="B.2. Gestion des horodatages ambigus ou invalides">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Annexe B. Support de date/heure </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> B.2. Gestion des horodatages ambigus ou invalides</td></tr></table></div><div class="sect1" id="DATETIME-INPUT-RULES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">B.1. Interprétation des Date/Heure saisies <a href="#DATETIME-INPUT-RULES" class="id_link">#</a></h2></div></div></div><p>
   Les chaînes en entrée de type date/heure sont décodées en utilisant le
   processus suivant.
  </p><div class="procedure"><ol class="procedure" type="1"><li class="step"><p>
     Diviser la chaîne saisie en lexèmes et catégoriser les lexèmes en
     chaînes, heures, fuseaux horaires et nombres.
    </p><ol type="a" class="substeps"><li class="step"><p>
       Si le lexème numérique contient un double-point (<code class="literal">:</code>),
       c'est une chaîne de type heure. On inclut tous les chiffres et
       double-points qui suivent.
      </p></li><li class="step"><p>
       Si le lexème numérique contient un tiret (<code class="literal">-</code>), une
       barre oblique (<code class="literal">/</code>) ou au moins deux points
       (<code class="literal">.</code>), c'est une chaîne de type date qui contient peut-être
       un mois sous forme textuelle. Si un lexème de date a déjà été reconnu, il
       est alors interprété comme un nom de fuseau horaire
       (par exemple <code class="literal">America/New_York</code>).
      </p></li><li class="step"><p>
       Si le lexème n'est que numérique alors il s'agit soit d'un champ simple
       soit d'une date concaténée ISO 8601 (<code class="literal">19990113</code> pour
       le 13 janvier 1999, par exemple) ou d'une heure concaténée ISO 8601
       (<code class="literal">141516</code> pour 14:15:16, par exemple).
      </p></li><li class="step"><p>
       Si le lexème débute par le signe plus (<code class="literal">+</code>) ou le
       signe  moins (<code class="literal">-</code>), alors il s'agit soit d'un fuseau horaire numérique,
       soit d'un champ spécial.
      </p></li></ol></li><li class="step"><p>
     Si le lexème est une chaîne texte alphabétique, le comparer avec les
     différentes chaînes possibles :
    </p><ol type="a" class="substeps"><li class="step"><p>
       Vérifier si le jeton correspond à une abréviation connue d'un fuseau
       horaire. Ces abréviations sont fournies par le fichier de configuration
       décrit dans <a class="xref" href="datetime-config-files.html" title="B.4. Fichiers de configuration date/heure">Section B.4</a>.
      </p></li><li class="step"><p>
       S'il n'est pas trouvé, rechercher dans la table interne
       pour vérifier si le lexème est une chaîne spéciale
       (<code class="literal">today</code>, par exemple),
       un jour (<code class="literal">Thursday</code>, par exemple),
       un mois (<code class="literal">January</code>, par exemple),
       ou du bruit (<code class="literal">at</code>, <code class="literal">on</code>, par exemple).
      </p></li><li class="step"><p>
       Si le lexème n'est toujours pas trouvé, une erreur est levée.
      </p></li></ol></li><li class="step"><p>
     Lorsque le lexème est un nombre ou un champ de nombre :
    </p><ol type="a" class="substeps"><li class="step"><p>
       S'il y a huit ou six chiffres,
       et qu'aucun autre champ date n'a été lu, alors il est interprété comme
       une <span class="quote">« <span class="quote">date concaténée</span> »</span> (<code class="literal">19990118</code> ou
       <code class="literal">990118</code>, par exemple).
       L'interprétation est <code class="literal">AAAAMMJJ</code> ou <code class="literal">AAMMJJ</code>.
      </p></li><li class="step"><p>
       Si le lexème est composé de trois chiffres
       et qu'une année est déjà lue, alors il est interprété comme un jour de l'année.
      </p></li><li class="step"><p>
       Si quatre ou six chiffres et une année sont déjà lus, alors il est
       interprété comme une heure (<code class="literal">HHMM</code> ou <code class="literal">HHMMSS</code>).
      </p></li><li class="step"><p>
       Si le lexème est composé de trois chiffres ou plus et qu'aucun champ
       date n'a été trouvé, il est interprété
       comme une année (cela impose l'ordre aa-mm-jj des champs dates restants).
      </p></li><li class="step"><p>
       Dans tous les autres cas, le champ date est supposé suivre l'ordre
       imposé par le paramètre
       <code class="varname">datestyle</code> : mm-jj-aa, jj-mm-aa, ou aa-mm-jj.
       Si un champ jour ou mois est en dehors des limites, une erreur est
       levée.
      </p></li></ol></li><li class="step"><p>
     Si BC est indiqué, le signe de l'année est inversé et un est ajouté pour
     le stockage interne.  (Il n'y a pas d'année zéro dans le calendrier Grégorien,
     alors numériquement 1 BC devient l'année zéro.)
    </p></li><li class="step"><p>
     Si BC n'est pas indiqué et que le champ année est composé de deux chiffres, alors
     l'année est ajustée à quatre chiffres. Si le champ vaut moins que 70,
     alors on ajoute 2000, sinon 1900.

     </p><div class="tip"><h3 class="title">Astuce</h3><p>
       Les années du calendrier Grégorien AD 1–99 peuvent être saisies avec 4
       chiffres, deux zéros en tête (<code class="literal">0099</code> pour
       AD 99, par exemple).
      </p></div><p>
    </p></li></ol></div></div></div></body></html>