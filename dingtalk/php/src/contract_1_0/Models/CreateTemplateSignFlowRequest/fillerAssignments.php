<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest;

use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest\fillerAssignments\fillerInfo;
use AlibabaCloud\Tea\Model;

class fillerAssignments extends Model
{
    /**
     * @description 调用方填写任务业务 ID。
     *
     * @var string
     */
    public $bizFillTaskId;

    /**
     * @description 模板填写方 ID。
     *
     * @var string
     */
    public $fillerId;

    /**
     * @description 动态填写方未跳过时必填；预填覆盖该方全部必填控件并跳过时可省略，但仍需 fillerId。
     *
     * @var fillerInfo
     */
    public $fillerInfo;
    protected $_name = [
        'bizFillTaskId' => 'bizFillTaskId',
        'fillerId' => 'fillerId',
        'fillerInfo' => 'fillerInfo',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->bizFillTaskId) {
            $res['bizFillTaskId'] = $this->bizFillTaskId;
        }
        if (null !== $this->fillerId) {
            $res['fillerId'] = $this->fillerId;
        }
        if (null !== $this->fillerInfo) {
            $res['fillerInfo'] = null !== $this->fillerInfo ? $this->fillerInfo->toMap() : null;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return fillerAssignments
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['bizFillTaskId'])) {
            $model->bizFillTaskId = $map['bizFillTaskId'];
        }
        if (isset($map['fillerId'])) {
            $model->fillerId = $map['fillerId'];
        }
        if (isset($map['fillerInfo'])) {
            $model->fillerInfo = fillerInfo::fromMap($map['fillerInfo']);
        }

        return $model;
    }
}
