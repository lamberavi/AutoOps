file { '/tmp/autoops-puppet-test.txt':
  ensure  => file,
  content => "AutoOps Puppet configuration is working!\n",
}
