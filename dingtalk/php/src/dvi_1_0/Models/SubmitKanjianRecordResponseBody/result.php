<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\SubmitKanjianRecordResponseBody;

use AlibabaCloud\Tea\Model;

class result extends Model
{
    /**
     * @example clip-001
     *
     * @var string
     */
    public $bizId;

    /**
     * @example exec0002
     *
     * @var string
     */
    public $executionId;

    /**
     * @example URL_EXPIRED
     *
     * @var string
     */
    public $reason;

    /**
     * @example record0001
     *
     * @var string
     */
    public $recordId;

    /**
     * @example uploading
     *
     * @var string
     */
    public $status;

    /**
     * @example 2
     *
     * @var string
     */
    public $versionNo;
    protected $_name = [
        'bizId' => 'bizId',
        'executionId' => 'executionId',
        'reason' => 'reason',
        'recordId' => 'recordId',
        'status' => 'status',
        'versionNo' => 'versionNo',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->bizId) {
            $res['bizId'] = $this->bizId;
        }
        if (null !== $this->executionId) {
            $res['executionId'] = $this->executionId;
        }
        if (null !== $this->reason) {
            $res['reason'] = $this->reason;
        }
        if (null !== $this->recordId) {
            $res['recordId'] = $this->recordId;
        }
        if (null !== $this->status) {
            $res['status'] = $this->status;
        }
        if (null !== $this->versionNo) {
            $res['versionNo'] = $this->versionNo;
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
        if (isset($map['bizId'])) {
            $model->bizId = $map['bizId'];
        }
        if (isset($map['executionId'])) {
            $model->executionId = $map['executionId'];
        }
        if (isset($map['reason'])) {
            $model->reason = $map['reason'];
        }
        if (isset($map['recordId'])) {
            $model->recordId = $map['recordId'];
        }
        if (isset($map['status'])) {
            $model->status = $map['status'];
        }
        if (isset($map['versionNo'])) {
            $model->versionNo = $map['versionNo'];
        }

        return $model;
    }
}
