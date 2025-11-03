<?php
echo "PHP_EXECUTION_TEST: ";
echo 50 - 40; // Должно вернуть 10 если PHP выполняется

echo "\nSERVER_INFO: ";
echo $_SERVER['SERVER_SOFTWARE'];

echo "\nTIMESTAMP: ";
echo time();
echo "\n";
?>