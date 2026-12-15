<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result\data;

use AlibabaCloud\Tea\Model;

class fillers extends Model
{
    /**
     * @description 负责的普通控件总数。
     *
     * @var int
     */
    public $componentCount;

    /**
     * @description 填写顺序。
     *
     * @var int
     */
    public $fillOrder;

    /**
     * @description 填写方 ID。
     *
     * @var string
     */
    public $fillerId;

    /**
     * @description 填写方类型；历史固定类型统一返回 FIXED_FILLER。
     *
     * @var string
     */
    public $fillerType;
    protected $_name = [
        'componentCount' => 'componentCount',
        'fillOrder' => 'fillOrder',
        'fillerId' => 'fillerId',
        'fillerType' => 'fillerType',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->componentCount) {
            $res['componentCount'] = $this->componentCount;
        }
        if (null !== $this->fillOrder) {
            $res['fillOrder'] = $this->fillOrder;
        }
        if (null !== $this->fillerId) {
            $res['fillerId'] = $this->fillerId;
        }
        if (null !== $this->fillerType) {
            $res['fillerType'] = $this->fillerType;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return fillers
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['componentCount'])) {
            $model->componentCount = $map['componentCount'];
        }
        if (isset($map['fillOrder'])) {
            $model->fillOrder = $map['fillOrder'];
        }
        if (isset($map['fillerId'])) {
            $model->fillerId = $map['fillerId'];
        }
        if (isset($map['fillerType'])) {
            $model->fillerType = $map['fillerType'];
        }

        return $model;
    }
}
