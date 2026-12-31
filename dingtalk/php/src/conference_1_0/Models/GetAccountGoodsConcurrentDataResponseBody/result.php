<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vconference_1_0\Models\GetAccountGoodsConcurrentDataResponseBody;

use AlibabaCloud\Tea\Model;

class result extends Model
{
    /**
     * @var string
     */
    public $confTime;

    /**
     * @var string
     */
    public $maxCount;

    /**
     * @var string
     */
    public $statDate;

    /**
     * @var string
     */
    public $statTag;

    /**
     * @var string
     */
    public $statType;
    protected $_name = [
        'confTime' => 'confTime',
        'maxCount' => 'maxCount',
        'statDate' => 'statDate',
        'statTag' => 'statTag',
        'statType' => 'statType',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->confTime) {
            $res['confTime'] = $this->confTime;
        }
        if (null !== $this->maxCount) {
            $res['maxCount'] = $this->maxCount;
        }
        if (null !== $this->statDate) {
            $res['statDate'] = $this->statDate;
        }
        if (null !== $this->statTag) {
            $res['statTag'] = $this->statTag;
        }
        if (null !== $this->statType) {
            $res['statType'] = $this->statType;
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
        if (isset($map['confTime'])) {
            $model->confTime = $map['confTime'];
        }
        if (isset($map['maxCount'])) {
            $model->maxCount = $map['maxCount'];
        }
        if (isset($map['statDate'])) {
            $model->statDate = $map['statDate'];
        }
        if (isset($map['statTag'])) {
            $model->statTag = $map['statTag'];
        }
        if (isset($map['statType'])) {
            $model->statType = $map['statType'];
        }

        return $model;
    }
}
