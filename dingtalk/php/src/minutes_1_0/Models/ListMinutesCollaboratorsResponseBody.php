<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vminutes_1_0\Models;

use AlibabaCloud\SDK\Dingtalk\Vminutes_1_0\Models\ListMinutesCollaboratorsResponseBody\groups;
use AlibabaCloud\SDK\Dingtalk\Vminutes_1_0\Models\ListMinutesCollaboratorsResponseBody\shareScopeConfig;
use AlibabaCloud\Tea\Model;

class ListMinutesCollaboratorsResponseBody extends Model
{
    /**
     * @var groups[]
     */
    public $groups;

    /**
     * @var shareScopeConfig
     */
    public $shareScopeConfig;

    /**
     * @var int
     */
    public $shareScopeVersion;
    protected $_name = [
        'groups' => 'groups',
        'shareScopeConfig' => 'shareScopeConfig',
        'shareScopeVersion' => 'shareScopeVersion',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->groups) {
            $res['groups'] = [];
            if (null !== $this->groups && \is_array($this->groups)) {
                $n = 0;
                foreach ($this->groups as $item) {
                    $res['groups'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->shareScopeConfig) {
            $res['shareScopeConfig'] = null !== $this->shareScopeConfig ? $this->shareScopeConfig->toMap() : null;
        }
        if (null !== $this->shareScopeVersion) {
            $res['shareScopeVersion'] = $this->shareScopeVersion;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return ListMinutesCollaboratorsResponseBody
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['groups'])) {
            if (!empty($map['groups'])) {
                $model->groups = [];
                $n = 0;
                foreach ($map['groups'] as $item) {
                    $model->groups[$n++] = null !== $item ? groups::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['shareScopeConfig'])) {
            $model->shareScopeConfig = shareScopeConfig::fromMap($map['shareScopeConfig']);
        }
        if (isset($map['shareScopeVersion'])) {
            $model->shareScopeVersion = $map['shareScopeVersion'];
        }

        return $model;
    }
}
