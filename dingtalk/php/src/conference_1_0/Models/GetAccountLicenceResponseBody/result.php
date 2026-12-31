<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models\GetAccountLicenceResponseBody;

use AlibabaCloud\Tea\Model;

class result extends Model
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
     * @var string
     */
    public $business;

    /**
     * @var string
     */
    public $endTime;

    /**
     * @var int
     */
    public $instanceId;

    /**
     * @var string
     */
    public $licenceName;

    /**
     * @var int
     */
    public $licenceType;

    /**
     * @var int
     */
    public $orderCount;

    /**
     * @var string
     */
    public $startTime;
    protected $_name = [
        'bizSubType' => 'bizSubType',
        'bizType' => 'bizType',
        'business' => 'business',
        'endTime' => 'endTime',
        'instanceId' => 'instanceId',
        'licenceName' => 'licenceName',
        'licenceType' => 'licenceType',
        'orderCount' => 'orderCount',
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
        if (null !== $this->instanceId) {
            $res['instanceId'] = $this->instanceId;
        }
        if (null !== $this->licenceName) {
            $res['licenceName'] = $this->licenceName;
        }
        if (null !== $this->licenceType) {
            $res['licenceType'] = $this->licenceType;
        }
        if (null !== $this->orderCount) {
            $res['orderCount'] = $this->orderCount;
        }
        if (null !== $this->startTime) {
            $res['startTime'] = $this->startTime;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return result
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
        if (isset($map['instanceId'])) {
            $model->instanceId = $map['instanceId'];
        }
        if (isset($map['licenceName'])) {
            $model->licenceName = $map['licenceName'];
        }
        if (isset($map['licenceType'])) {
            $model->licenceType = $map['licenceType'];
        }
        if (isset($map['orderCount'])) {
            $model->orderCount = $map['orderCount'];
        }
        if (isset($map['startTime'])) {
            $model->startTime = $map['startTime'];
        }

        return $model;
    }
}
