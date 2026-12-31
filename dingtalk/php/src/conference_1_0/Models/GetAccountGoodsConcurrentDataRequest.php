<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models;

use AlibabaCloud\Tea\Model;

class GetAccountGoodsConcurrentDataRequest extends Model
{
    /**
     * @var string
     */
    public $bizSubType;

    /**
     * @var string
     */
    public $bizType;

    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $business;

    /**
     * @description This parameter is required.
     *
     * @example 2026-12-31
     *
     * @var string
     */
    public $endTime;

    /**
     * @var string
     */
    public $resourceType;

    /**
     * @description This parameter is required.
     *
     * @example 2026-12-01
     *
     * @var string
     */
    public $startTime;
    protected $_name = [
        'bizSubType' => 'bizSubType',
        'bizType' => 'bizType',
        'business' => 'business',
        'endTime' => 'endTime',
        'resourceType' => 'resourceType',
        'startTime' => 'startTime',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->bizSubType) {
            $res['bizSubType'] = $this->bizSubType;
        }
        if (null !== $this->bizType) {
            $res['bizType'] = $this->bizType;
        }
        if (null !== $this->business) {
            $res['business'] = $this->business;
        }
        if (null !== $this->endTime) {
            $res['endTime'] = $this->endTime;
        }
        if (null !== $this->resourceType) {
            $res['resourceType'] = $this->resourceType;
        }
        if (null !== $this->startTime) {
            $res['startTime'] = $this->startTime;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return GetAccountGoodsConcurrentDataRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['bizSubType'])) {
            $model->bizSubType = $map['bizSubType'];
        }
        if (isset($map['bizType'])) {
            $model->bizType = $map['bizType'];
        }
        if (isset($map['business'])) {
            $model->business = $map['business'];
        }
        if (isset($map['endTime'])) {
            $model->endTime = $map['endTime'];
        }
        if (isset($map['resourceType'])) {
            $model->resourceType = $map['resourceType'];
        }
        if (isset($map['startTime'])) {
            $model->startTime = $map['startTime'];
        }

        return $model;
    }
}
