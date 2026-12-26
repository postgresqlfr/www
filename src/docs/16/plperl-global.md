<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>45.4. Valeurs globales dans PL/Perl</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plperl-builtins.html" title="45.3. Fonctions incluses" /><link rel="next" href="plperl-trusted.html" title="45.5. Niveaux de confiance de PL/Perl" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plperl.html">PL/Perl  --  Langage de procédures Perl</a></span> » <span class="breadcrumb-node">Valeurs globales dans PL/Perl</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plperl-builtins.html" title="45.3. Fonctions incluses">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plperl.html" title="Chapitre 45. PL/Perl  --  Langage de procédures Perl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plperl-trusted.html" title="45.5. Niveaux de confiance de PL/Perl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">45.3. Fonctions incluses </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 45.5. Niveaux de confiance de PL/Perl</td></tr></table></div><div class="sect1" id="PLPERL-GLOBAL"><div class="titlepage"><div><div><h2 class="title" style="clear: both">45.4. Valeurs globales dans PL/Perl <a href="#PLPERL-GLOBAL" class="id_link">#</a></h2></div></div></div><p>
   Vous pouvez utiliser le hachage global <code class="varname">%_SHARED</code> pour
   stocker les données, incluant les références de code, entre les appels de
   fonction pour la durée de vie de la session en cours.
  </p><p>
   Voici un exemple simple pour des données partagées :
   </p><pre class="programlisting">CREATE OR REPLACE FUNCTION set_var(name text, val text) RETURNS text AS $$
if ($_SHARED{$_[0]} = $_[1]) {
      return 'ok';
} else {
      return "Ne peux pas initialiser la variable partagée $_[0] à $_[1]";
}
$$ LANGUAGE plperl;

CREATE OR REPLACE FUNCTION get_var(name text) RETURNS text AS $$
      return $_SHARED{$_[0]};
$$ LANGUAGE plperl;

SELECT set_var('sample', 'Bonjour, PL/Perl ! Comment va ?');
SELECT get_var('sample');</pre><p>
  </p><p>
    Voici un exemple légèrement plus compliqué utilisant une référence de
    code :

    </p><pre class="programlisting">CREATE OR REPLACE FUNCTION ma_fonction() RETURNS void AS $$
$_SHARED{myquote} = sub {
      my $arg = shift;
      $arg =~ s/(['\\])/\\$1/g;
      return "'$arg'";
      };
$$ LANGUAGE plperl;

SELECT ma_fonction(); /* initialise la fonction */

/* Initialise une fonction qui utilise la fonction quote */

CREATE OR REPLACE FUNCTION utilise_quote(TEXT) RETURNS text AS $$
      my $text_to_quote = shift;
      my $qfunc = $_SHARED{myquote};
      return &amp;$qfunc($text_to_quote);
$$ LANGUAGE plperl;</pre><p>

    (Vous pouviez avoir remplacé le code ci-dessus avec la seule ligne
    <code class="literal">return $_SHARED{myquote}-&gt;($_[0]);</code>
    au prix d'une mauvaise lisibilité.)
  </p><p>
   Pour des raisons de sécurité, PL/Perl exécute des fonctions appelées par
   un rôle SQL dans un interpréteur Perl séparé pour ce rôle. Ceci empêche
   l'interférence accidentelle ou malicieuse d'un utilisateur avec le
   comportement des fonctions PL/Perl d'un autre utilisateur. Chaque
   interpréteur a sa propre valeur de la variable
   <code class="varname">%_SHARED</code> et des autres états globaux. Du coup, deux
   fonctions PL/Perl partageront la même valeur de <code class="varname">%_SHARED</code>
   si et seulement si elles sont exécutées par le même rôle SQL. Dans une
   application où une session seule exécute du code sous plusieurs rôles SQL
   (via des fonctions <code class="literal">SECURITY DEFINER</code>, l'utilisation de
   <code class="command">SET ROLE</code>, etc), vous pouvez avoir besoin de mettre en place des
   étapes explicites pour vous assurer que les fonctions PL/Perl peuvent
   partager des données <code class="varname">%_SHARED</code>. Pour cela, assurez-vous
   que les fonctions qui doivent communiquer ont pour propriétaire le même
   utilisateur et marquez les comme <code class="literal">SECURITY DEFINER</code>. Bien sûr,
   vous devez faire attention à ce que ces fonctions ne puissent pas être
   utilisées pour faire des choses qu'elles ne sont pas sensées faire.
  </p></div></div></body></html>