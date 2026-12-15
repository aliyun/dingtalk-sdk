<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vminutes_1_0\Models;

use AlibabaCloud\Tea\Model;

class SendSmartDeviceRecordCommandRequest extends Model
{
    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $action;

    /**
     * @var string[]
     */
    public $attributes;

    /**
     * @var int
     */
    public $expireTime;

    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $sn;

    /**
     * @description This parameter is required.
     *
     * @var int
     */
    public $taskType;
    protected $_name = [
        'action' => 'action',
        'attributes' => 'attributes',
        'expireTime' => 'expireTime',
        'sn' => 'sn',
        'taskType' => 'taskType',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->action) {
            $res['action'] = $this->action;
        }
        if (null !== $this->attributes) {
            $res['attributes'] = $this->attributes;
        }
        if (null !== $this->expireTime) {
            $res['expireTime'] = $this->expireTime;
        }
        if (null !== $this->sn) {
            $res['sn'] = $this->sn;
        }
        if (null !== $this->taskType) {
            $res['taskType'] = $this->taskType;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return SendSmartDeviceRecordCommandRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['action'])) {
            $model->action = $map['action'];
        }
        if (isset($map['attributes'])) {
            $model->attributes = $map['attributes'];
        }
        if (isset($map['expireTime'])) {
            $model->expireTime = $map['expireTime'];
        }
        if (isset($map['sn'])) {
            $model->sn = $map['sn'];
        }
        if (isset($map['taskType'])) {
            $model->taskType = $map['taskType'];
        }

        return $model;
    }
}
