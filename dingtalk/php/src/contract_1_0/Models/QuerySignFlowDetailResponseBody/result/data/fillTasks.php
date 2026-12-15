<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QuerySignFlowDetailResponseBody\result\data;

use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QuerySignFlowDetailResponseBody\result\data\fillTasks\fillerInfo;
use AlibabaCloud\Tea\Model;

class fillTasks extends Model
{
    /**
     * @description 激活时间，毫秒；跳过或未激活时为空。
     *
     * @var int
     */
    public $activateTime;

    /**
     * @description 调用方填写任务业务 ID。
     *
     * @var string
     */
    public $bizFillTaskId;

    /**
     * @description 创建时间，毫秒。
     *
     * @var int
     */
    public $createTime;

    /**
     * @description 填写顺序。
     *
     * @var int
     */
    public $fillOrder;

    /**
     * @description 填写任务 ID。
     *
     * @var string
     */
    public $fillTaskId;

    /**
     * @description 模板填写方 ID。
     *
     * @var string
     */
    public $fillerId;

    /**
     * @description 填写人信息，手机号脱敏。
     *
     * @var fillerInfo
     */
    public $fillerInfo;

    /**
     * @description 填写方名称快照。
     *
     * @var string
     */
    public $fillerName;

    /**
     * @description 完成或跳过时间，毫秒。
     *
     * @var int
     */
    public $finishTime;

    /**
     * @description 发起时预填控件数。
     *
     * @var int
     */
    public $prefilledComponentCount;

    /**
     * @description WAITING / RUNNING / FINISHED / SKIPPED / CANCELED。
     *
     * @var string
     */
    public $taskStatus;

    /**
     * @description 负责控件总数。
     *
     * @var int
     */
    public $totalComponentCount;
    protected $_name = [
        'activateTime' => 'activateTime',
        'bizFillTaskId' => 'bizFillTaskId',
        'createTime' => 'createTime',
        'fillOrder' => 'fillOrder',
        'fillTaskId' => 'fillTaskId',
        'fillerId' => 'fillerId',
        'fillerInfo' => 'fillerInfo',
        'fillerName' => 'fillerName',
        'finishTime' => 'finishTime',
        'prefilledComponentCount' => 'prefilledComponentCount',
        'taskStatus' => 'taskStatus',
        'totalComponentCount' => 'totalComponentCount',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->activateTime) {
            $res['activateTime'] = $this->activateTime;
        }
        if (null !== $this->bizFillTaskId) {
            $res['bizFillTaskId'] = $this->bizFillTaskId;
        }
        if (null !== $this->createTime) {
            $res['createTime'] = $this->createTime;
        }
        if (null !== $this->fillOrder) {
            $res['fillOrder'] = $this->fillOrder;
        }
        if (null !== $this->fillTaskId) {
            $res['fillTaskId'] = $this->fillTaskId;
        }
        if (null !== $this->fillerId) {
            $res['fillerId'] = $this->fillerId;
        }
        if (null !== $this->fillerInfo) {
            $res['fillerInfo'] = null !== $this->fillerInfo ? $this->fillerInfo->toMap() : null;
        }
        if (null !== $this->fillerName) {
            $res['fillerName'] = $this->fillerName;
        }
        if (null !== $this->finishTime) {
            $res['finishTime'] = $this->finishTime;
        }
        if (null !== $this->prefilledComponentCount) {
            $res['prefilledComponentCount'] = $this->prefilledComponentCount;
        }
        if (null !== $this->taskStatus) {
            $res['taskStatus'] = $this->taskStatus;
        }
        if (null !== $this->totalComponentCount) {
            $res['totalComponentCount'] = $this->totalComponentCount;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return fillTasks
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['activateTime'])) {
            $model->activateTime = $map['activateTime'];
        }
        if (isset($map['bizFillTaskId'])) {
            $model->bizFillTaskId = $map['bizFillTaskId'];
        }
        if (isset($map['createTime'])) {
            $model->createTime = $map['createTime'];
        }
        if (isset($map['fillOrder'])) {
            $model->fillOrder = $map['fillOrder'];
        }
        if (isset($map['fillTaskId'])) {
            $model->fillTaskId = $map['fillTaskId'];
        }
        if (isset($map['fillerId'])) {
            $model->fillerId = $map['fillerId'];
        }
        if (isset($map['fillerInfo'])) {
            $model->fillerInfo = fillerInfo::fromMap($map['fillerInfo']);
        }
        if (isset($map['fillerName'])) {
            $model->fillerName = $map['fillerName'];
        }
        if (isset($map['finishTime'])) {
            $model->finishTime = $map['finishTime'];
        }
        if (isset($map['prefilledComponentCount'])) {
            $model->prefilledComponentCount = $map['prefilledComponentCount'];
        }
        if (isset($map['taskStatus'])) {
            $model->taskStatus = $map['taskStatus'];
        }
        if (isset($map['totalComponentCount'])) {
            $model->totalComponentCount = $map['totalComponentCount'];
        }

        return $model;
    }
}
